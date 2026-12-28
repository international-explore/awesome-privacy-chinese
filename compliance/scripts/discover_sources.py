#!/usr/bin/env python3
"""Enumerate official Chinese regulatory documents from CAC topical & policy
columns, TC260 static lists, and MIIT cybersecurity bureau API, and report
what is not yet archived.

    python3 scripts/discover_sources.py                 # list candidates
    python3 scripts/discover_sources.py --json out.json # machine-readable
    python3 scripts/discover_sources.py --cac-only      # CAC hubs only
    python3 scripts/discover_sources.py --hub <url>     # crawl one extra CAC hub

Standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SOURCES_FILE = REPO / "scripts" / "sources.json"

USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
)
TIMEOUT = 30
DELAY_SECONDS = 0.6
MAX_PAGES = 12

# Expanded CAC hubs: 数据专栏 (sjzl) + 政策法规 (fl/xzfg/bmgz/gfxwj) + 网信发布 (wxfb) + 网络安全 (wlaq).
# Single-page hubs (bmgz, wxfb) stop automatically when index_2 returns 404 or empty.
CAC_HUBS = {
    "CAC·数据专栏总入口": "https://www.cac.gov.cn/wxzw/sjzl/A093708index_1.htm",
    "CAC·数据专栏政策法规": "https://www.cac.gov.cn/wxzw/sjzl/zcfg/A09370805index_1.htm",
    "CAC·数据出境安全评估": "https://www.cac.gov.cn/wxzw/sjzl/sjcjaqpg/A09370801index_1.htm",
    "CAC·个人信息出境标准合同": "https://www.cac.gov.cn/wxzw/sjzl/grxxcjbzht/A09370802index_1.htm",
    "CAC·个人信息出境认证": "https://www.cac.gov.cn/wxzw/sjzl/grxxcjrz/A09370803index_1.htm",
    "CAC·个人信息保护": "https://www.cac.gov.cn/wxzw/sjzl/grxxbh/A09370804index_1.htm",
    "CAC·数据出境负面清单": "https://www.cac.gov.cn/wxzw/sjzl/sjcjfmqd/A09370806index_1.htm",
    "CAC·数据专栏工作动态": "https://www.cac.gov.cn/wxzw/sjzl/gzdt/A09370807index_1.htm",
    "CAC·法律": "https://www.cac.gov.cn/wxzw/zcfg/fl/A09370301index_1.htm",
    "CAC·行政法规": "https://www.cac.gov.cn/wxzw/zcfg/xzfg/A09370302index_1.htm",
    "CAC·部门规章": "https://www.cac.gov.cn/wxzw/zcfg/bmgz/A09370303index_1.htm",
    "CAC·规范性文件": "https://www.cac.gov.cn/wxzw/zcfg/gfxwj/A09370305index_1.htm",
    "CAC·网信发布": "https://www.cac.gov.cn/wxzw/wxfb/A093702index_1.htm",
    "CAC·网络安全": "https://www.cac.gov.cn/wxzw/wlaq/A093705index_1.htm",
}

# Verified TC260 static HTML lists (avoid legacy /portal/ and /front/ SPA shells).
TC260_HUBS = {
    "TC260·通知公告": "https://www.tc260.org.cn/tc260/tzgg/list.shtml",
    "TC260·实践指南": "https://www.tc260.org.cn/tc260/sjzn/list.shtml",
    "TC260·新闻动态": "https://www.tc260.org.cn/tc260/xwdt1/list.shtml",
}

# Verified MIIT Cybersecurity Administration (网安局) Hanweb JSON API endpoint.
MIIT_WAJ_API = (
    "https://www.miit.gov.cn/api-gateway/jpaas-publish-server/front/page/build/unit"
    "?parseType=buildstatic&webId=8d828e408d90447786ddbe128d495e9e"
    "&tplSetId=209741b2109044b5b7695700b2bec37e&pageType=column"
    "&tagId=%E5%BD%93%E5%89%8D%E6%A0%8F%E7%9B%AE_list&editType=null"
    "&pageId=4898f73c820b4300b942e918a5c12a31"
)
MIIT_WAJ_REFERER = "https://www.miit.gov.cn/jgsj/waj/wjfb/index.html"

# Tolerates href="x", href='x' and bare href=x (CAC uses the last form).
LINK_RE = re.compile(
    r"""href=(?:"([^"]+)"|'([^']+)'|([^\s>]+))[^>]*?title=(?:"([^"]*)"|'([^']*)')""",
    re.I,
)
ANCHOR_RE = re.compile(
    r"""<a\b[^>]*href=(?:"([^"]+)"|'([^']+)'|([^\s>]+))[^>]*>(.*?)</a>""",
    re.I | re.S,
)
DOC_RE = re.compile(r"/c_\d{10,}\.htm")
DATE_RE = re.compile(r"(\d{4}-\d{2}-\d{2})")


def fetch(url: str, headers: dict[str, str] | None = None) -> str | None:
    hdrs = {"User-Agent": USER_AGENT}
    if headers:
        hdrs.update(headers)
    try:
        req = urllib.request.Request(url, headers=hdrs)
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            return resp.read().decode("utf-8", errors="replace")
    except (urllib.error.URLError, OSError, ValueError):
        return None


def normalise(href: str, base: str = "https://www.cac.gov.cn") -> str:
    if href.startswith("//"):
        return "https:" + href
    return urllib.parse.urljoin(base, href)


def strip_tags(s: str) -> str:
    return " ".join(re.sub(r"<[^>]+>", " ", s).split()).strip()


def extract_cac_documents(html: str) -> list[dict]:
    """Pull (url, title, date) pairs out of a CAC index page."""
    out: list[dict] = []
    seen: set[str] = set()
    for match in LINK_RE.finditer(html):
        href = match.group(1) or match.group(2) or match.group(3) or ""
        title = (match.group(4) or match.group(5) or "").strip()
        if not href or not DOC_RE.search(href) or not title:
            continue
        url = normalise(href, "https://www.cac.gov.cn")
        if url in seen:
            continue
        seen.add(url)
        tail = html[match.end() : match.end() + 400]
        date_match = DATE_RE.search(tail)
        out.append({"url": url, "title": title, "date": date_match.group(1) if date_match else ""})
    # Fallback for anchors without title= attribute
    for match in ANCHOR_RE.finditer(html):
        href = match.group(1) or match.group(2) or match.group(3) or ""
        if not href or not DOC_RE.search(href):
            continue
        url = normalise(href, "https://www.cac.gov.cn")
        if url in seen:
            continue
        title = strip_tags(match.group(4))
        if len(title) < 4:
            continue
        seen.add(url)
        tail = html[match.end() : match.end() + 400]
        date_match = DATE_RE.search(tail)
        out.append({"url": url, "title": title, "date": date_match.group(1) if date_match else ""})
    return out


def crawl_cac_hub(name: str, base_url: str) -> list[dict]:
    """Walk index_1, index_2 ... until a page yields 404 or no new documents."""
    found: dict[str, dict] = {}
    for page in range(1, MAX_PAGES + 1):
        url = re.sub(r"index_\d+\.htm$", f"index_{page}.htm", base_url)
        html = fetch(url)
        if html is None:
            break
        docs = extract_cac_documents(html)
        fresh = [d for d in docs if d["url"] not in found]
        if not fresh:
            break
        for d in fresh:
            d["hub"] = name
            found[d["url"]] = d
        # Single-page columns (bmgz, wxfb) do not have index_2; break early on HTTP 404 next loop
        time.sleep(DELAY_SECONDS)
    return list(found.values())


def crawl_tc260_hub(name: str, url: str) -> list[dict]:
    html = fetch(url)
    if not html:
        return []
    out: list[dict] = []
    seen: set[str] = set()
    for match in ANCHOR_RE.finditer(html):
        href = match.group(1) or match.group(2) or match.group(3) or ""
        if not re.search(r"/tc260/(?:tzgg|sjzn|xwdt1)/\d{6}/[^\"']+\.(?:shtml|pdf)", href):
            continue
        full_url = normalise(href, "https://www.tc260.org.cn")
        if full_url in seen:
            continue
        title = strip_tags(match.group(4))
        if len(title) < 4:
            continue
        seen.add(full_url)
        ctx = html[max(0, match.start() - 120) : match.end() + 300]
        dm = DATE_RE.search(ctx)
        out.append({"url": full_url, "title": title, "date": dm.group(1) if dm else "", "hub": name})
    return out


def crawl_miit_waj() -> list[dict]:
    raw = fetch(MIIT_WAJ_API, headers={"Referer": MIIT_WAJ_REFERER, "Accept": "application/json"})
    if not raw:
        return []
    try:
        payload = json.loads(raw)
        html = (payload.get("data") or {}).get("html") or ""
    except ValueError:
        return []
    out: list[dict] = []
    seen: set[str] = set()
    for match in ANCHOR_RE.finditer(html):
        href = match.group(1) or match.group(2) or match.group(3) or ""
        if not href or not href.endswith(".html"):
            continue
        full_url = normalise(href, "https://www.miit.gov.cn")
        if full_url in seen:
            continue
        title = strip_tags(match.group(4))
        if len(title) < 4:
            continue
        seen.add(full_url)
        tail = html[match.end() : match.end() + 250]
        dm = DATE_RE.search(tail)
        out.append({"url": full_url, "title": title, "date": dm.group(1) if dm else "", "hub": "MIIT·网安局文件"})
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", metavar="PATH", help="write candidates as JSON")
    parser.add_argument("--hub", metavar="URL", action="append", default=[], help="extra CAC hub URL")
    parser.add_argument("--cac-only", action="store_true", help="only crawl CAC hubs")
    parser.add_argument("--all", action="store_true", help="list archived ones too")
    args = parser.parse_args()

    spec = json.loads(SOURCES_FILE.read_text(encoding="utf-8"))
    archived = {s["url"].replace("http://", "https://") for s in spec["sources"]}

    hubs = dict(CAC_HUBS)
    for i, extra in enumerate(args.hub, start=1):
        hubs[f"custom-{i}"] = extra

    all_docs: list[dict] = []
    for name, url in hubs.items():
        docs = crawl_cac_hub(name, url)
        print(f"  {name:<26} {len(docs):>3} 篇", file=sys.stderr)
        all_docs.extend(docs)

    if not args.cac_only:
        for name, url in TC260_HUBS.items():
            docs = crawl_tc260_hub(name, url)
            print(f"  {name:<26} {len(docs):>3} 篇", file=sys.stderr)
            all_docs.extend(docs)
            time.sleep(DELAY_SECONDS)
        miit_docs = crawl_miit_waj()
        print(f"  {'MIIT·网安局文件':<26} {len(miit_docs):>3} 篇", file=sys.stderr)
        all_docs.extend(miit_docs)

    by_url: dict[str, dict] = {}
    for d in all_docs:
        by_url.setdefault(d["url"], d)

    candidates = [
        d for d in by_url.values()
        if args.all or d["url"].replace("http://", "https://") not in archived
    ]
    candidates.sort(key=lambda d: (d.get("date") or "", d["title"]), reverse=True)

    print(f"\n枚举 {len(by_url)} 篇,其中未收录 {len(candidates)} 篇\n", file=sys.stderr)
    for d in candidates[:60]:
        print(f"{d.get('date','          '):<12} [{d['hub']}] {d['title']}")
        print(f"             {d['url']}")
    if len(candidates) > 60:
        print(f"... ({len(candidates) - 60} more omitted; use --json to inspect all)", file=sys.stderr)

    if args.json:
        Path(args.json).write_text(
            json.dumps(candidates, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        print(f"\n-> {args.json}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
