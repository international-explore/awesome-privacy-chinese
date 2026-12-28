#!/usr/bin/env python3
"""Multi-source daily regulatory & OSS privacy library radar.

Standard library only (optional `gh` CLI used only when `--include-oss` is set).
Designed for daily unattended execution by ~/svc/privacy-reg-radar/ and manual CLI runs:

    python3 scripts/radar_crawl.py --out /tmp/radar.json
    python3 scripts/radar_crawl.py --out /tmp/radar.json --include-oss
    python3 scripts/radar_crawl.py --milestones-only

Collects 32 verified Tier-1 official feeds across:
  - CN (11): CAC (sjzl/zcfg-fl/zcfg-xzfg/bmgz/gfxwj/wxfb/wlaq), TC260 static lists (tzgg/sjzn/xwdt), MIIT Hanweb JSON API
  - EU (6): EDPB RSS (news + publications), CNIL RSS, EC Digital Strategy RSS, EDPS News RSS, EUR-Lex CELLAR SPARQL recent acts
  - UK (3): legislation.gov.uk Atom feeds (ukpga, uksi Statutory Instruments, new)
  - US (7): Federal Register API v1 (FTC/DOJ/NIST + DHS/HHS/SEC/CFPB), NIST News RSS, NIST Cyber Insights Blog RSS,
            NIST CSRC drafts JSON (utf-8-sig), CISA News RSS, California CPPA HTML
  - APAC & Canada (4): SG IMDA press, JP PPC press notices, KR PIPC board notices, CA OPC news
  - ISO (1): committee.iso.org standard edition watcher (ISO/IEC 27701, 42001, 27018, 42005 — no Cloudflare WAF)
  - Upcoming Regulatory Effective-Date Milestone Watchdog (next 90 days from global_regid_catalog.json)
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html as html_lib
import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

import discover_sources as cn_disc  # noqa: E402

BEIJING = dt.timezone(dt.timedelta(hours=8))
USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
)
TIMEOUT = 25

PRIVACY_AI_KW = re.compile(
    r"\b(privacy|personal data|data protection|data security|gdpr|ai act|artificial intelligence|"
    r"cyber|biometric|children|coppa|cross[- ]border|security|encryption|digital identity|algorithm|"
    r"model|sbom|hipaa|circia|agentic|deepfake|automated decision|data broker|breach|ransomware)\b",
    re.I,
)
DOC_ID_RE = re.compile(
    r"(?:GB(?:/[TZ])?\s*\d+(?:\.\d+)?-\d{4}|TC260-PG-\d+[A-Z]?|国信办(?:发文|通字)〔\d{4}〕\d+号|"
    r"网安秘字〔\d{4}〕\d+号|令\s*第\d+号|CELEX:\w+|Regulation\s*\(EU\)\s*\d{4}/\d+|"
    r"Directive\s*\(EU\)\s*\d{4}/\d+|\d+\s*CFR\s*Part\s*\d+|NIST\s+(?:AI|CSWP|SP)\s*[\d.-]+|"
    r"ISO/IEC\s*\d+(?::\d{4})?)",
    re.I,
)

ISO_COMMITTEE_TARGETS = ("27701", "42001", "27018", "42005")

# Verified single-topic GitHub search queries (never use parenthesized topic OR syntax!)
GITHUB_OSS_QUERIES = [
    ("pii_redaction_synthetic", "topic:pii archived:false stars:>=100"),
    ("pii_redaction_synthetic", "topic:anonymization archived:false stars:>=100"),
    ("privacy_as_code_compliance", "topic:privacy-engineering archived:false stars:>=50"),
    ("privacy_as_code_compliance", "topic:compliance-as-code archived:false stars:>=50"),
    ("privacy_as_code_compliance", "topic:consent-management archived:false stars:>=100"),
    ("pets", "topic:differential-privacy archived:false stars:>=150"),
    ("pets", "topic:homomorphic-encryption archived:false stars:>=150"),
    ("pets", "topic:federated-learning archived:false stars:>=300"),
    ("pets", "topic:confidential-computing archived:false stars:>=100"),
    ("ai_llm_security", "topic:llm-security archived:false stars:>=200"),
    ("ai_llm_security", "topic:guardrails archived:false stars:>=200"),
    ("data_governance_access", "topic:data-governance archived:false stars:>=200"),
    ("secret_scanning_dlp", "topic:secret-scanning archived:false stars:>=150"),
    ("regulatory_legal_schemas", "topic:oscal archived:false stars:>=30"),
]


def http_get(
    url: str,
    headers: dict[str, str] | None = None,
    decode_sig: bool = False,
    timeout: int = TIMEOUT,
) -> tuple[str | None, str | None]:
    hdrs = {"User-Agent": USER_AGENT}
    if headers:
        hdrs.update(headers)
    try:
        req = urllib.request.Request(url, headers=hdrs)
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
            enc = "utf-8-sig" if decode_sig else (resp.headers.get_content_charset() or "utf-8")
            return raw.decode(enc, errors="replace"), None
    except Exception as exc:
        return None, f"{type(exc).__name__}: {exc}"


def extract_doc_identifiers(text: str) -> list[str]:
    return sorted(set(m.group(0).strip() for m in DOC_ID_RE.finditer(text or "")))


def make_item(
    *,
    source_id: str,
    jurisdiction: str,
    title: str,
    url: str,
    published: str = "",
    summary: str = "",
) -> dict:
    clean_title = " ".join(html_lib.unescape(title or "").split()).strip()
    clean_url = (url or "").strip()
    clean_summary = " ".join(html_lib.unescape(summary or "").split())[:280]
    fp = hashlib.sha256(f"{source_id}|{clean_url}".encode("utf-8")).hexdigest()[:16]
    return {
        "fingerprint": fp,
        "source_id": source_id,
        "jurisdiction": jurisdiction,
        "title": clean_title,
        "url": clean_url,
        "published": (published or "").strip()[:10],
        "detected_identifiers": extract_doc_identifiers(f"{clean_title} {clean_summary}"),
        "summary": clean_summary,
    }


def parse_rss_or_atom(xml_text: str, source_id: str, jurisdiction: str, keyword_filter: bool = False) -> list[dict]:
    items: list[dict] = []
    try:
        root = ET.fromstring(xml_text.strip())
    except ET.ParseError:
        return items

    # RSS <item>
    for el in root.findall(".//item"):
        title = (el.findtext("title") or "").strip()
        link = (el.findtext("link") or "").strip()
        pub = (el.findtext("pubDate") or el.findtext("{http://purl.org/dc/elements/1.1/}date") or "").strip()
        desc = re.sub(r"<[^>]+>", " ", el.findtext("description") or "")
        if not title or not link:
            continue
        if keyword_filter and not PRIVACY_AI_KW.search(f"{title} {desc}"):
            continue
        items.append(make_item(source_id=source_id, jurisdiction=jurisdiction, title=title, url=link, published=pub, summary=desc))

    # Atom <entry>
    ns = {"a": "http://www.w3.org/2005/Atom"}
    for el in root.findall(".//a:entry", ns):
        title = (el.findtext("a:title", default="", namespaces=ns) or "").strip()
        link = ""
        for l_el in el.findall("a:link", ns):
            if l_el.attrib.get("rel", "alternate") == "alternate" and l_el.attrib.get("href"):
                link = l_el.attrib["href"]
                break
        if not link:
            l_el = el.find("a:link", ns)
            if l_el is not None:
                link = l_el.attrib.get("href", "")
        pub = (el.findtext("a:updated", default="", namespaces=ns) or el.findtext("a:published", default="", namespaces=ns) or "").strip()
        summary = re.sub(r"<[^>]+>", " ", el.findtext("a:summary", default="", namespaces=ns) or "")
        if not title or not link:
            continue
        if keyword_filter and not PRIVACY_AI_KW.search(f"{title} {summary}"):
            continue
        items.append(make_item(source_id=source_id, jurisdiction=jurisdiction, title=title, url=link, published=pub, summary=summary))
    return items


def collect_cn() -> tuple[list[dict], list[dict]]:
    items: list[dict] = []
    health: list[dict] = []
    # Targeted high-signal CAC hubs (including statutory laws & administrative regulations)
    cac_daily = {
        "cn-cac-sjzl": cn_disc.CAC_HUBS["CAC·数据专栏总入口"],
        "cn-cac-zcfg-fl": cn_disc.CAC_HUBS["CAC·法律"],
        "cn-cac-zcfg-xzfg": cn_disc.CAC_HUBS["CAC·行政法规"],
        "cn-cac-bmgz": cn_disc.CAC_HUBS["CAC·部门规章"],
        "cn-cac-gfxwj": cn_disc.CAC_HUBS["CAC·规范性文件"],
        "cn-cac-wxfb": cn_disc.CAC_HUBS["CAC·网信发布"],
        "cn-cac-wlaq": cn_disc.CAC_HUBS["CAC·网络安全"],
    }
    for sid, url in cac_daily.items():
        html, err = http_get(url)
        if not html:
            health.append({"source_id": sid, "ok": False, "count": 0, "error": err})
            continue
        docs = cn_disc.extract_cac_documents(html)
        health.append({"source_id": sid, "ok": len(docs) > 0, "count": len(docs), "error": "" if docs else "0 docs extracted"})
        for d in docs[:25]:
            items.append(make_item(source_id=sid, jurisdiction="CN", title=d["title"], url=d["url"], published=d.get("date", "")))
        time.sleep(0.3)

    for label, url in cn_disc.TC260_HUBS.items():
        sid = "cn-tc260-" + ("tzgg" if "通知" in label else "sjzn" if "实践" in label else "xwdt")
        docs = cn_disc.crawl_tc260_hub(label, url)
        health.append({"source_id": sid, "ok": len(docs) > 0, "count": len(docs), "error": "" if docs else "0 docs extracted"})
        for d in docs[:20]:
            items.append(make_item(source_id=sid, jurisdiction="CN", title=d["title"], url=d["url"], published=d.get("date", "")))
        time.sleep(0.3)

    miit_docs = cn_disc.crawl_miit_waj()
    health.append({"source_id": "cn-miit-hanweb-api", "ok": len(miit_docs) > 0, "count": len(miit_docs), "error": "" if miit_docs else "0 docs extracted"})
    for d in miit_docs[:25]:
        items.append(make_item(source_id="cn-miit-hanweb-api", jurisdiction="CN", title=d["title"], url=d["url"], published=d.get("date", "")))

    return items, health


def _collect_federal_register(source_id: str, agencies: list[str]) -> tuple[list[dict], dict]:
    params = "&".join(f"conditions[agencies][]={urllib.parse.quote(a)}" for a in agencies)
    url = f"https://www.federalregister.gov/api/v1/documents.json?per_page=20&order=newest&{params}"
    raw, err = http_get(url, headers={"Accept": "application/json"})
    if not raw:
        return [], {"source_id": source_id, "ok": False, "count": 0, "error": err}
    try:
        data = json.loads(raw)
        results = data.get("results") or []
        matched = []
        for r in results:
            title = r.get("title") or ""
            abstract = r.get("abstract") or ""
            if not PRIVACY_AI_KW.search(f"{title} {abstract}"):
                continue
            doc_no = r.get("document_number") or ""
            citation = r.get("citation") or ""
            matched.append(
                make_item(
                    source_id=source_id,
                    jurisdiction="US",
                    title=f"{title} ({doc_no})" if doc_no else title,
                    url=r.get("html_url") or "",
                    published=r.get("publication_date") or "",
                    summary=f"{citation} {abstract}".strip(),
                )
            )
        return matched, {"source_id": source_id, "ok": len(results) > 0, "count": len(matched), "raw_total": len(results), "error": ""}
    except ValueError as exc:
        return [], {"source_id": source_id, "ok": False, "count": 0, "error": str(exc)}


def _collect_eu_cellar_sparql() -> tuple[list[dict], dict]:
    """Query EUR-Lex CELLAR SPARQL using indexed CELEX prefix + work_date_document subquery."""
    today = dt.datetime.now(BEIJING).date()
    since_date = (today - dt.timedelta(days=120)).isoformat()
    years = sorted({today.year, (today - dt.timedelta(days=120)).year})
    celex_conds = " || ".join(
        f'STRSTARTS(?celex, "3{y}R") || STRSTARTS(?celex, "3{y}L")' for y in years
    )
    sparql = (
        "PREFIX cdm: <http://publications.europa.eu/ontology/cdm#>\n"
        "PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>\n"
        "SELECT ?celex ?date ?title WHERE {\n"
        "  {\n"
        "    SELECT DISTINCT ?work ?celex ?date WHERE {\n"
        "      ?work cdm:resource_legal_id_celex ?celex .\n"
        "      ?work cdm:work_date_document ?date .\n"
        f'      FILTER(?date >= "{since_date}"^^xsd:date && ({celex_conds}))\n'
        "    } ORDER BY DESC(?date) LIMIT 25\n"
        "  }\n"
        "  OPTIONAL {\n"
        "    ?expr cdm:expression_belongs_to_work ?work .\n"
        "    ?expr cdm:expression_uses_language <http://publications.europa.eu/resource/authority/language/ENG> .\n"
        "    ?expr cdm:expression_title ?title .\n"
        "  }\n"
        "} ORDER BY DESC(?date)"
    )
    url = "https://publications.europa.eu/webapi/rdf/sparql?query=" + urllib.parse.quote(sparql)
    raw, err = http_get(url, headers={"Accept": "application/sparql-results+json"}, timeout=35)
    if not raw:
        return [], {"source_id": "eu-cellar-sparql", "ok": False, "count": 0, "error": err}
    try:
        payload = json.loads(raw)
        bindings = (payload.get("results") or {}).get("bindings") or []
        matched: list[dict] = []
        seen_celex: set[str] = set()
        for row in bindings:
            celex = (row.get("celex") or {}).get("value") or ""
            if not celex or celex in seen_celex:
                continue
            seen_celex.add(celex)
            title = (row.get("title") or {}).get("value") or f"CELEX:{celex}"
            pub = (row.get("date") or {}).get("value") or ""
            if not PRIVACY_AI_KW.search(title):
                continue
            matched.append(
                make_item(
                    source_id="eu-cellar-sparql",
                    jurisdiction="EU",
                    title=f"CELEX:{celex} — {title}",
                    url=f"https://publications.europa.eu/resource/celex/{celex}",
                    published=pub,
                )
            )
        return matched, {
            "source_id": "eu-cellar-sparql",
            "ok": len(bindings) > 0,
            "count": len(matched),
            "raw_total": len(seen_celex),
            "error": "" if bindings else "0 CELLAR bindings",
        }
    except ValueError as exc:
        return [], {"source_id": "eu-cellar-sparql", "ok": False, "count": 0, "error": str(exc)}


def _collect_sg_imda_press() -> tuple[list[dict], dict]:
    url = "https://www.imda.gov.sg/resources/press-releases-factsheets-and-speeches"
    html, err = http_get(url)
    if not html:
        return [], {"source_id": "sg-imda-press", "ok": False, "count": 0, "error": err}
    raw_links: list[tuple[str, str]] = []
    seen: set[str] = set()
    # IMDA newsroom cards carry the article title in aria-label on the anchor link
    tag_re = re.compile(
        r"""<a\b([^>]*href=["'](/resources/press-releases-factsheets-and-speeches/[^"'#?]+)["'][^>]*)>(.*?)</a>""",
        re.I | re.S,
    )
    aria_re = re.compile(r"""aria-label=["']([^"']+)["']""", re.I)
    for m in tag_re.finditer(html):
        attrs, href, inner = m.group(1), m.group(2), m.group(3)
        full = urllib.parse.urljoin("https://www.imda.gov.sg", href)
        if full in seen:
            continue
        seen.add(full)
        am = aria_re.search(attrs)
        title = am.group(1) if am else cn_disc.strip_tags(inner)
        if not title:
            title = href.rsplit("/", 1)[-1].replace("-", " ").title()
        raw_links.append((full, title))
    matched = [
        make_item(source_id="sg-imda-press", jurisdiction="SG", title=title, url=full)
        for full, title in raw_links
        if PRIVACY_AI_KW.search(title)
    ]
    return matched[:15], {
        "source_id": "sg-imda-press",
        "ok": len(raw_links) > 0,
        "count": len(matched),
        "raw_total": len(raw_links),
        "error": "" if raw_links else "0 IMDA press links extracted",
    }


def _collect_jp_ppc_news() -> tuple[list[dict], dict]:
    # Year-agnostic press hub always lists the latest official PPC Japan press notices
    url = "https://www.ppc.go.jp/news/press/"
    html, err = http_get(url)
    if not html:
        return [], {"source_id": "jp-ppc-news", "ok": False, "count": 0, "error": err}
    found: list[dict] = []
    seen: set[str] = set()
    for m in cn_disc.ANCHOR_RE.finditer(html):
        href = m.group(1) or m.group(2) or m.group(3) or ""
        if not re.search(r"/news/press/202\d/\d{6}", href):
            continue
        full = urllib.parse.urljoin("https://www.ppc.go.jp", href)
        if full in seen:
            continue
        seen.add(full)
        title = cn_disc.strip_tags(m.group(4))
        if len(title) < 4:
            continue
        dm = re.search(r"/202\d/(\d{2})(\d{2})(\d{2})", href)
        pub = f"20{dm.group(1)}-{dm.group(2)}-{dm.group(3)}" if dm else ""
        found.append(make_item(source_id="jp-ppc-news", jurisdiction="JP", title=title, url=full, published=pub))
    return found[:20], {
        "source_id": "jp-ppc-news",
        "ok": len(found) > 0,
        "count": len(found),
        "error": "" if found else "0 PPC press notices extracted",
    }


def _collect_kr_pipc_bbs() -> tuple[list[dict], dict]:
    url = "https://pipc.go.kr/np/cop/bbs/selectBoardList.do?bbsId=BS074&mCode=C020010000"
    html, err = http_get(url)
    if not html:
        return [], {"source_id": "kr-pipc-bbs", "ok": False, "count": 0, "error": err}
    found: list[dict] = []
    seen: set[str] = set()
    for m in cn_disc.ANCHOR_RE.finditer(html):
        href = m.group(1) or m.group(2) or m.group(3) or ""
        if "nttId=" not in href:
            continue
        full = urllib.parse.urljoin("https://pipc.go.kr", html_lib.unescape(href))
        if full in seen:
            continue
        seen.add(full)
        title = re.sub(r"\s+N$", "", cn_disc.strip_tags(m.group(4))).strip()
        if len(title) < 4:
            continue
        tail = html[m.end() : m.end() + 400]
        dm = re.search(r"(202\d)[.-](\d{2})[.-](\d{2})", tail)
        pub = f"{dm.group(1)}-{dm.group(2)}-{dm.group(3)}" if dm else ""
        found.append(make_item(source_id="kr-pipc-bbs", jurisdiction="KR", title=title, url=full, published=pub))
    return found[:15], {
        "source_id": "kr-pipc-bbs",
        "ok": len(found) > 0,
        "count": len(found),
        "error": "" if found else "0 PIPC notices extracted",
    }


def _collect_ca_opc_news() -> tuple[list[dict], dict]:
    url = "https://www.priv.gc.ca/en/opc-news/news-and-announcements/"
    html, err = http_get(url)
    if not html:
        return [], {"source_id": "ca-opc-news", "ok": False, "count": 0, "error": err}
    found: list[dict] = []
    seen: set[str] = set()
    for m in cn_disc.ANCHOR_RE.finditer(html):
        href = m.group(1) or m.group(2) or m.group(3) or ""
        if not re.search(r"/en/opc-news/news-and-announcements/202\d/[^/]+/?$", href):
            continue
        full = urllib.parse.urljoin("https://www.priv.gc.ca", href)
        if full in seen:
            continue
        seen.add(full)
        title = cn_disc.strip_tags(m.group(4))
        if len(title) < 8:
            continue
        dm = re.search(r"/20(\d{2})/[a-z-]+_(\d{2})(\d{2})(\d{2})/?$", href)
        pub = f"20{dm.group(2)}-{dm.group(3)}-{dm.group(4)}" if dm else ""
        found.append(make_item(source_id="ca-opc-news", jurisdiction="CA", title=title, url=full, published=pub))
    return found[:15], {
        "source_id": "ca-opc-news",
        "ok": len(found) > 0,
        "count": len(found),
        "error": "" if found else "0 OPC news links extracted",
    }


def _collect_iso_committee_watch() -> tuple[list[dict], dict]:
    """Monitor ISO privacy & AI standards via committee.iso.org (no Cloudflare 403 WAF)."""
    found: list[dict] = []
    errs: list[str] = []
    today = dt.datetime.now(BEIJING).date().isoformat()
    for num in ISO_COMMITTEE_TARGETS:
        url = f"https://committee.iso.org/standard/{num}"
        html, err = http_get(url)
        if not html:
            errs.append(f"{num}: {err}")
            continue
        tm = re.search(r"<title[^>]*>(.*?)</title>", html, re.I | re.S)
        title = " ".join(html_lib.unescape(tm.group(1)).split()) if tm else f"ISO/IEC {num}"
        found.append(
            make_item(
                source_id="iso-committee-watch",
                jurisdiction="ISO",
                title=title,
                url=url,
                published=today,
                summary=f"Live edition check via committee.iso.org/standard/{num}",
            )
        )
        time.sleep(0.2)
    ok = len(found) == len(ISO_COMMITTEE_TARGETS)
    return found, {
        "source_id": "iso-committee-watch",
        "ok": ok,
        "count": len(found),
        "error": "; ".join(errs) if errs else "",
    }


def collect_global() -> tuple[list[dict], list[dict]]:
    items: list[dict] = []
    health: list[dict] = []

    rss_feeds = [
        ("eu-edpb-news", "EU", "https://www.edpb.europa.eu/feed/news_en", False),
        ("eu-edpb-pubs", "EU", "https://www.edpb.europa.eu/feed/publications_en", False),
        ("eu-cnil-en", "EU", "https://www.cnil.fr/en/rss.xml", False),
        ("eu-ec-digital-rss", "EU", "https://digital-strategy.ec.europa.eu/en/rss.xml", False),
        ("eu-edps-rss", "EU", "https://www.edps.europa.eu/feed/news_en", False),
        ("uk-legislation-ukpga", "UK", "https://www.legislation.gov.uk/ukpga/data.feed", True),
        ("uk-legislation-uksi", "UK", "https://www.legislation.gov.uk/uksi/data.feed", True),
        ("uk-legislation-new", "UK", "https://www.legislation.gov.uk/new/data.feed", True),
        ("us-nist-news", "US", "https://www.nist.gov/news-events/news/rss.xml", True),
        ("us-nist-cyber-blog-rss", "US", "https://www.nist.gov/blogs/cybersecurity-insights/rss.xml", True),
        ("us-cisa-news-rss", "US", "https://www.cisa.gov/news.xml", True),
    ]
    for sid, jur, url, filt in rss_feeds:
        text, err = http_get(url)
        if not text:
            health.append({"source_id": sid, "ok": False, "count": 0, "error": err})
            continue
        parsed = parse_rss_or_atom(text, sid, jur, keyword_filter=filt)
        # Note: keyword-filtered feeds can legitimately yield 0 on quiet days; mark ok if XML parsed
        xml_ok = True
        try:
            ET.fromstring(text.strip())
        except ET.ParseError:
            xml_ok = False
        health.append({"source_id": sid, "ok": xml_ok and (len(parsed) > 0 or filt), "count": len(parsed), "error": "" if xml_ok else "XML parse failed"})
        items.extend(parsed[:20])

    # EUR-Lex CELLAR SPARQL recent EU Regulations & Directives
    cellar_items, cellar_health = _collect_eu_cellar_sparql()
    health.append(cellar_health)
    items.extend(cellar_items)

    # US Federal Register JSON API v1 (core: FTC/DOJ/NIST + expanded: DHS/HHS/SEC/CFPB)
    fr_core_items, fr_core_health = _collect_federal_register(
        "us-federalregister-api",
        [
            "federal-trade-commission",
            "justice-department",
            "national-institute-of-standards-and-technology",
        ],
    )
    health.append(fr_core_health)
    items.extend(fr_core_items)

    fr_exp_items, fr_exp_health = _collect_federal_register(
        "us-federalregister-api-expanded",
        [
            "homeland-security-department",
            "health-and-human-services-department",
            "securities-and-exchange-commission",
            "consumer-financial-protection-bureau",
        ],
    )
    health.append(fr_exp_health)
    items.extend(fr_exp_items)

    # NIST CSRC open-for-comment drafts JSON (UTF-8 BOM safe; shape: {"title", "entries": [...]})
    nist_drafts_url = "https://csrc.nist.gov/CSRC/media/feeds/pubs/drafts-open-for-comment.json"
    raw, err = http_get(nist_drafts_url, decode_sig=True)
    if raw:
        try:
            payload = json.loads(raw)
            drafts = payload.get("entries") if isinstance(payload, dict) else (payload if isinstance(payload, list) else None)
            if isinstance(drafts, list):
                health.append({"source_id": "us-nist-csrc-drafts", "ok": True, "count": len(drafts), "error": ""})
                for d in drafts[:20]:
                    doc_id = d.get("docIdentifier") or ""
                    title = d.get("title") or ""
                    href = d.get("url") or d.get("link") or (d.get("id") if str(d.get("id", "")).startswith("http") else "")
                    if href and not href.startswith("http"):
                        href = "https://csrc.nist.gov" + href
                    items.append(
                        make_item(
                            source_id="us-nist-csrc-drafts",
                            jurisdiction="US",
                            title=f"{doc_id}: {title}".strip(": "),
                            url=href,
                            published=str(d.get("publishedDate") or d.get("updated") or d.get("date") or "")[:10],
                            summary=str(d.get("summary") or d.get("abstract") or d.get("status") or ""),
                        )
                    )
            else:
                health.append({"source_id": "us-nist-csrc-drafts", "ok": False, "count": 0, "error": "unexpected JSON shape"})
        except ValueError as exc:
            health.append({"source_id": "us-nist-csrc-drafts", "ok": False, "count": 0, "error": str(exc)})
    else:
        health.append({"source_id": "us-nist-csrc-drafts", "ok": False, "count": 0, "error": err})

    # US California CPPA announcements HTML
    cppa_url = "https://cppa.ca.gov/announcements/"
    html, err = http_get(cppa_url)
    if html:
        found_cppa = []
        seen_c: set[str] = set()
        for m in cn_disc.ANCHOR_RE.finditer(html):
            href = m.group(1) or m.group(2) or m.group(3) or ""
            title = cn_disc.strip_tags(m.group(4))
            if not href or len(title) < 12:
                continue
            if not (re.search(r"/announcements/202\d/", href) or re.match(r"^202\d/\d{8}(?:_\d+)?\.html$", href)):
                continue
            full = urllib.parse.urljoin("https://cppa.ca.gov/announcements/", href)
            if full in seen_c:
                continue
            seen_c.add(full)
            dm = re.search(r"(202\d)-?(\d{2})-?(\d{2})", href)
            pub = f"{dm.group(1)}-{dm.group(2)}-{dm.group(3)}" if dm else ""
            found_cppa.append(make_item(source_id="us-cppa-html", jurisdiction="US-CA", title=title, url=full, published=pub))
        health.append({"source_id": "us-cppa-html", "ok": len(found_cppa) > 0, "count": len(found_cppa), "error": "" if found_cppa else "0 announcements extracted"})
        items.extend(found_cppa[:15])
    else:
        health.append({"source_id": "us-cppa-html", "ok": False, "count": 0, "error": err})

    # APAC, Canada & ISO committee watchers
    for collector in (
        _collect_sg_imda_press,
        _collect_jp_ppc_news,
        _collect_kr_pipc_bbs,
        _collect_ca_opc_news,
        _collect_iso_committee_watch,
    ):
        c_items, c_health = collector()
        health.append(c_health)
        items.extend(c_items)

    return items, health


def collect_oss_candidates(since_days: int = 180) -> tuple[list[dict], list[dict]]:
    """Query GitHub Search API via authenticated `gh api` for active privacy/security OSS repos."""
    since_push = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=since_days)).strftime("%Y-%m-%d")
    existing_path = REPO / "data" / "oss_libraries.json"
    known_names: set[str] = set()
    if existing_path.exists():
        try:
            known_names = {r["full_name"].lower() for r in json.loads(existing_path.read_text(encoding="utf-8")).get("records", [])}
        except Exception:
            pass

    blacklist_re = re.compile(r"\b(awesome[- ]|curated list|jailbreak|shellcode|webshell|edr bypass)\b", re.I)
    by_id: dict[int, dict] = {}
    health: list[dict] = []

    for cat, base_q in GITHUB_OSS_QUERIES:
        q = f"{base_q} pushed:>={since_push}"
        url = f"search/repositories?q={urllib.parse.quote(q)}&sort=stars&per_page=15"
        try:
            proc = subprocess.run(["gh", "api", url], capture_output=True, text=True, timeout=30, check=False)
            if proc.returncode != 0:
                health.append({"source_id": f"gh-{cat}", "query": base_q, "ok": False, "count": 0, "error": proc.stderr[:160]})
                continue
            payload = json.loads(proc.stdout)
            repos = payload.get("items") or []
            health.append({"source_id": f"gh-{cat}", "query": base_q, "ok": True, "count": len(repos), "error": ""})
            for r in repos:
                fn = r.get("full_name") or ""
                if not fn or fn.lower() in known_names:
                    continue
                if r.get("archived") or r.get("fork") or r.get("disabled"):
                    continue
                desc = r.get("description") or ""
                if blacklist_re.search(f"{fn} {desc}"):
                    continue
                rid = int(r["id"])
                if rid not in by_id:
                    by_id[rid] = {
                        "repo_id": rid,
                        "full_name": fn,
                        "url": r.get("html_url"),
                        "category_hint": cat,
                        "stargazers_count": r.get("stargazers_count", 0),
                        "language": r.get("language") or "",
                        "license": (r.get("license") or {}).get("spdx_id") or "",
                        "created_at": (r.get("created_at") or "")[:10],
                        "pushed_at": (r.get("pushed_at") or "")[:10],
                        "description": desc[:200],
                    }
        except Exception as exc:
            health.append({"source_id": f"gh-{cat}", "query": base_q, "ok": False, "count": 0, "error": str(exc)})
        time.sleep(2.2)

    candidates = sorted(by_id.values(), key=lambda x: (-x["stargazers_count"], x["full_name"]))
    return candidates, health


def check_upcoming_milestones(window_days: int = 90) -> list[dict]:
    """Scan global_regid_catalog.json for upcoming effective/milestone dates within window_days."""
    catalog_path = REPO / "data" / "global_regid_catalog.json"
    if not catalog_path.exists():
        return []
    today = dt.datetime.now(BEIJING).date()
    by_key: dict[tuple[str, str], dict] = {}
    data = json.loads(catalog_path.read_text(encoding="utf-8"))
    for rec in data.get("records", []):
        dates_to_check: list[tuple[str, str]] = []
        for m in rec.get("milestones") or []:
            if re.match(r"^\d{4}-\d{2}-\d{2}$", m.get("date", "")):
                dates_to_check.append((m["date"], m.get("scope", "Milestone")))
        if rec.get("effective_date") and re.match(r"^\d{4}-\d{2}-\d{2}$", rec["effective_date"]):
            dates_to_check.append((rec["effective_date"], "Effective date"))
        for d_str, scope in dates_to_check:
            key = (rec["reg_id"], d_str)
            if key in by_key:
                continue
            d_obj = dt.date.fromisoformat(d_str)
            delta = (d_obj - today).days
            if 0 <= delta <= window_days:
                by_key[key] = {
                    "days_remaining": delta,
                    "date": d_str,
                    "reg_id": rec["reg_id"],
                    "jurisdiction": rec["jurisdiction"],
                    "title_zh": rec["title_zh"],
                    "scope": scope,
                    "official_url": rec.get("official_url", ""),
                }
    upcoming = sorted(by_key.values(), key=lambda x: (x["days_remaining"], x["reg_id"]))
    return upcoming


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", metavar="PATH", help="write JSON radar snapshot to PATH")
    parser.add_argument("--include-oss", action="store_true", help="also discover new GitHub OSS privacy libraries")
    parser.add_argument("--milestones-only", action="store_true", help="only print upcoming regulatory milestones")
    parser.add_argument("--milestone-days", type=int, default=90)
    args = parser.parse_args()

    milestones = check_upcoming_milestones(window_days=args.milestone_days)
    if args.milestones_only:
        print(json.dumps(milestones, ensure_ascii=False, indent=2))
        return 0

    cn_items, cn_health = collect_cn()
    gl_items, gl_health = collect_global()
    oss_items, oss_health = collect_oss_candidates() if args.include_oss else ([], [])

    # Deduplicate regulatory items by URL
    by_url: dict[str, dict] = {}
    for it in cn_items + gl_items:
        if it["url"] and it["url"] not in by_url:
            by_url[it["url"]] = it

    reg_items = sorted(by_url.values(), key=lambda x: (x.get("published") or "", x["source_id"]), reverse=True)
    all_health = cn_health + gl_health + oss_health
    failed_sources = [h for h in all_health if not h.get("ok")]

    payload = {
        "generated_at": dt.datetime.now(BEIJING).isoformat(timespec="seconds"),
        "timezone": "Asia/Shanghai (UTC+8)",
        "summary": {
            "regulatory_items": len(reg_items),
            "oss_candidates": len(oss_items),
            "upcoming_milestones_90d": len(milestones),
            "sources_checked": len(all_health),
            "sources_ok": len(all_health) - len(failed_sources),
            "sources_failed": len(failed_sources),
        },
        "upcoming_milestones": milestones,
        "source_health": all_health,
        "regulatory_items": reg_items,
        "oss_candidates": oss_items[:50],
    }

    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Radar snapshot written to {args.out}: {payload['summary']}", file=sys.stderr)
    else:
        print(json.dumps(payload["summary"], ensure_ascii=False, indent=2))
        print("\nUpcoming 90d milestones:", file=sys.stderr)
        for m in milestones:
            print(f"  T-{m['days_remaining']:>2}d ({m['date']}) [{m['reg_id']}] {m['title_zh']} — {m['scope']}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
