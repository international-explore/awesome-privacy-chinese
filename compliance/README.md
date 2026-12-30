# 中国数据与隐私合规资料库 · China Data Compliance [![Validate](https://github.com/international-explore/china-data-compliance/actions/workflows/validate.yml/badge.svg)](https://github.com/international-explore/china-data-compliance/actions/workflows/validate.yml) [![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/) [![Last Commit](https://img.shields.io/github/last-commit/international-explore/china-data-compliance)](https://github.com/international-explore/china-data-compliance/commits/main)

> **English Overview**: A machine-readable, SHA-256-verifiable corpus of China & global data security, privacy, and AI compliance instruments — **91 archived official primary sources**, **168 verbatim script-verified quotes**, **50 Chinese laws/rules/standards** (`data/regulations.json`), **81 cross-jurisdiction canonical Regulation Identifiers (`RegID v1.0`)** (`data/global_regid_catalog.json`), **107 live-verified active OSS privacy, PETs, AI-security & SBOM libraries** (`data/oss_libraries.json`), and a zero-dependency daily regulatory radar covering **32 official Tier-1 feeds** (`scripts/radar_crawl.py`). Designed as an auditable foundation for privacy/compliance-as-code engineering.

中国数据/隐私合规的**可核验**参考库:法律法规体系、国家标准、执法案例、数据跨境、生成式 AI 合规、全球法规标识库（RegID）与活跃开源隐私安全库。

**这个库和别的整理有什么不同:进入 `data/` 的每一条事实都附一段来源原文的逐字引文,由脚本自动比对归档核验。**

- **91 份官方来源全部归档在仓内**（覆盖 2016–2026 年底全国人大、国务院、网信办令第 11–25 号、公安部、国密局、工信部、TC260 实践指南等），每份记录来源 URL、取回时间与 **sha256**（原始字节与抽取文本各一份摘要）。clone 下来**离线**就能复核，也能验证归档没被改过。
- **168 条引文 + 61 处数量口径由脚本逐字校验**，改一个字 CI 就红。
- **81 条跨法域统一法规标识（RegID v1.0）** + **107 个实测活跃的开源隐私/数据安全/AI护栏/SBOM库** + **32 个官方一手数据源每日雷达**，可直接作为合规工程、策略引擎与 RAG 检索的机读底座。

**脚本保证的是什么、不保证什么**(重要):脚本校验「引文确实逐字存在于归档原文」与「摘要里的数量与原文一致」;**引文与摘要的语义对应关系是人工核对的**。文档正文中尚未取得归档佐证的条目一律标 ⚠️,并写明「这条我能不能自己查」。

> 更新至 **2026-12 · 北京时间**。本库是资料汇编,**不是法律意见**;以官方原文为准。

## 快速开始

```bash
# 1) 离线复核(推荐先跑这个):不联网、不装依赖,秒级校验 91 份归档与 168 条引文
python3 scripts/validate.py

# 2) 看国内监管又发了什么(联网,枚举 CAC 数据专栏/政策法规(含法律与行政法规)/网信发布 + TC260 + 工信部)
python3 scripts/discover_sources.py

# 3) 运行每日全球+国内法规与开源库雷达(32 个官方 Tier-1 源 + 未来 90 天法规生效里程碑预警)
python3 scripts/radar_crawl.py --out /tmp/radar.json
python3 scripts/radar_crawl.py --milestones-only

# 4) 仅在新增/刷新来源时运行(联网;会重写 sources/MANIFEST.json)
python3 scripts/fetch_sources.py --only <source-id>
```

归档已随仓提交,**克隆后无需下载任何东西**即可完整复核。

## 目录

| # | 文件 | 你能拿到什么 |
|---|---|---|
| 01 | [法律法规体系](docs/01-法律法规体系.md) | 三法一条例时间线;**网络安全法 2026-01-01 修订版**;24 小时事件报告;大型平台 5000万/1000万门槛 |
| 02 | [国家标准与 TC260 实践指南](docs/02-国家标准与TC260实践指南.md) | 10 项已发布国标按用途对号入座;在研强标预警;征求意见稿 vs 定稿辨析(⚠️ 国标正文均未归档) |
| 03 | [执法案例库](docs/03-执法案例库.md) | 三批通报逐类拆解;**SDK 方独立义务**;下架处置比例;可测量阈值(4 次点击/15 个工作日) |
| 04 | [数据跨境专题](docs/04-数据跨境专题.md) | 三条路径完整制度;**安评有效期 2→3 年**的陷阱;认证办法令第20号;3 家认证机构 |
| 05 | [生成式 AI 与新兴技术](docs/05-生成式AI与新兴技术合规.md) | 备案适用范围与豁免;**前端公示义务**;prompt 日志红线;人脸识别架构级限制 |
| 06 | [数据分类分级与合规审计](docs/06-数据分类分级与合规审计.md) | **风险评估办法 2026-08-20 已施行**;DPO 报送渠道与死线;大型处理者征求意见稿预案 |
| 07 | [金融信息服务数据分类分级](docs/07-金融信息服务数据分类分级.md) | 行业专题:四级分级、3/9/67 三层分类、六步流程、六部门多头监管 |

**机读数据**
- [`data/obligations.csv`](data/obligations.csv) — **84 条义务记录**(门槛/期限/备案/豁免/罚则),每条带逐字可验证引文。
  其中 **70 条现行有效**、10 条征求意见稿(未生效)、3 条已被取代口径(保留以标明演进)、1 条待明确。
  按 `kind`(deadline/threshold/filing/…)与 `topic` 筛选可当合规日历骨架用;**具体到期日需按各条的触发事件自行推算**,本表不含日期列。
- [`data/regulations.json`](data/regulations.json) — **50 部**中国法规、规章、国标与实践指南（全部附规范 `reg_id` 与逐字核验引文）
- [`data/global_regid_catalog.json`](data/global_regid_catalog.json) — **81 条**跨法域规范法规标识（RegID v1.0），覆盖 CN / EU / UK / US（联邦 + 14 州隐私/AI 法）/ SG / VN / MY / IN / JP / KR / AU / ISO，含官方文号、施行/生效里程碑与抓取源映射
- [`data/oss_libraries.json`](data/oss_libraries.json) — **107 个**实测活跃的开源隐私、脱敏、PETs（MPC/DP/FHE/TEE）、AI/Agent 安全护栏与红队、数据血缘治理、机密扫描与 SBOM/软件供应链合规库（零归档、零僵尸仓，含有效许可证与最近活跃时间）
- [`data/enforcement_cases.csv`](data/enforcement_cases.csv) — 13 条执法记录
- schema 见 [`data/schema/`](data/schema/)

**归档原文**:[`sources/`](sources/) — `raw/` 原始字节、`text/` 可检索全文、[`MANIFEST.json`](sources/MANIFEST.json) 记录 URL/sha256/取回时间

## 合规框架一览

```
                    ┌── 网络安全法 (CSL, 2017-06-01;2025 修订,2026-01-01 施行)
   上位法律 ────────┼── 数据安全法 (DSL, 2021-09-01)
                    └── 个人信息保护法 (PIPL, 2021-11-01)
                              │
   行政法规 ──────── 网络数据安全管理条例 (国务院令第790号, 2025-01-01)
                     未成年人网络保护条例 (2024-01-01)
                              │
   部门规章/规定 ── 数据出境规定(令16) · 合规审计办法(令18) · 人脸识别办法(令19)
                     生成式AI暂行办法(令15) · 算法推荐规定 · 深度合成规定 · 汽车数据规定
                              │
   国家标准/实践指南 ── GB/T 43697 分类分级 · GB/T 45654 生成式AI(⚠️ 仅归档条目页,无正文) · TC260 系列指南
```

## 关键时间线

| 生效 | 文件 | 类型 |
|---|---|---|
| 2022-02-15 | 网络安全审查办法 | 部门规章 |
| 2022-09-01 | 数据出境安全评估办法 | 部门规章 |
| 2023-06-01 | 个人信息出境标准合同办法 | 部门规章 |
| 2023-08-15 | 生成式人工智能服务管理暂行办法 | 部门规章 |
| 2024-01-01 | 未成年人网络保护条例 | 行政法规 |
| 2024-03-22 | 促进和规范数据跨境流动规定 | 部门规章 |
| 2024-10-01 | GB/T 43697-2024 数据分类分级规则 | 国标 |
| 2025-01-01 | 网络数据安全管理条例 | 行政法规 |
| 2025-05-01 | 个人信息保护合规审计管理办法 | 部门规章 |
| 2025-06-01 | 人脸识别技术应用安全管理办法 | 部门规章 |
| 2025-08-29 | 个人信息保护负责人信息报送(存量截止日) | 公告 |
| **2026-01-01** | **网络安全法(修订后)** | **法律** |
| **2026-01-01** | **个人信息出境认证办法(令第20号)** | **部门规章** |
| **2026-04-01** | **未成年人用户数量巨大网络平台认定办法(国信办发文〔2026〕2号)** | **规范性文件** |
| **2026-07-15** | **人工智能拟人化互动服务管理暂行办法(令第21号)** | **部门规章** |
| **2026-08-20** | **网络数据安全风险评估办法(令第24号全文已归档)** | **部门规章** |
| **2026-09-01** | **小型个人信息处理者简化措施规定(令第25号) / MCN 多渠道分发规定(令第23号)** | **部门规章** |
| **2027-01-01** | **GB 46864-2025 电子产品信息清除技术要求（强标） / 加州 CPPA ADMT 全面合规 / 科罗拉多 ADMT 法案（SB26-189）** | **强标/海外** |
| **2027-03-01** | **分布式数字身份互通互认应用规定(国信办发文〔2026〕9号，待施行)** | **规范性文件** |

**每年固定死线**:1 月底前报送上一年度未成年人个保合规审计;12 月 15 日前报送年度汽车数据安全管理情况。

## 数据纪律

1. **无官方来源不进库**——每条事实可追到 `sources/` 里一份归档原文。
2. **区分发布日、签署日与施行日**——三者常被合写,是错误高发区。
3. **征求意见稿绝不当已发布标准引用**——标 `draft_for_comment`。
4. **口径冲突并列标注,不私自二选一**——例:2025 年 App 通报数量,官方口径「1100 余款」与行业梳理口径「近 4000 款」并存,差异源于是否合并各部委/地方/SDK 统计。
5. **未取得原文佐证的一律标 ⚠️**,不为了完整而编。
6. **一切时间为北京时间(UTC+8)**。

校验由 `scripts/validate.py` 自动执行,CI 在每个 PR 上重跑——违反上述规则会直接挡住合并。

## 贡献

欢迎补充与勘误,规则见 [CONTRIBUTING.md](CONTRIBUTING.md)。**勘误请附官方原文的原句**——我们按引文改,不按印象改。

## 引用本库

本库提供标准 [`CITATION.cff`](CITATION.cff) 引用元数据，也可按以下格式署名：

```
中国数据与隐私合规资料库(china-data-compliance)
https://github.com/international-explore/china-data-compliance
以 CC BY 4.0 授权;如有改动请注明。
```

## 许可

原创部分(`docs/` 编纂、`data/`、`scripts/`)以 [CC BY 4.0](LICENSE) 提供(LICENSE 为官方完整文本)。
`sources/` 下归档的法律法规与官方文件原文**不属于著作权保护对象**(《著作权法》第五条),归档仅用于核验与复现。
完整的许可范围、署名方式与免责声明见 **[NOTICE.md](NOTICE.md)**。

## 维护

更新流程、三道自动闸的作用、以及**本库已知的局限**见 **[MAINTENANCE.md](MAINTENANCE.md)**。

## 稳定来源
- 网信办 [cac.gov.cn](https://www.cac.gov.cn) · 全国人大 [npc.gov.cn](http://www.npc.gov.cn) · 中国政府网 [gov.cn](https://www.gov.cn)
- 全国网安标委 [tc260.org.cn](https://www.tc260.org.cn) · 国标平台 [openstd.samr.gov.cn](https://openstd.samr.gov.cn)
