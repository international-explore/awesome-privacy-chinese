# 国内隐私技术与数据合规交流 · Awesome Privacy Chinese [![Awesome](https://awesome.re/badge-flat.svg)](https://awesome.re) [![License](https://img.shields.io/github/license/international-explore/awesome-privacy-chinese.svg?color=green)](https://github.com/international-explore/awesome-privacy-chinese/blob/main/LICENSE) ![](https://img.shields.io/github/last-commit/international-explore/awesome-privacy-chinese)

> **English Overview**: Curated Chinese & global data privacy, data security, and AI compliance knowledge base — spanning a **SHA-256-verifiable primary law archive** (standalone repo: [`international-explore/china-data-compliance`](https://github.com/international-explore/china-data-compliance), mirrored in [`./compliance/`](./compliance/), 91 official archives & 168 verbatim script-verified quotes), a **cross-jurisdiction canonical Regulation Identifier (`RegID v1.0`) catalog (81 instruments)**, **105 live-verified active open-source privacy/PETs/AI-security/SBOM libraries**, a **32-source daily regulatory radar**, whitepapers, and engineering practices.

> 旨在收集和分享隐私保护、数据安全与 AI 合规相关的一手法规、规范标识、活跃开源库、隐私计算技术、白皮书与落地实践（2026-12 更新）。

## 内容目录
* 领域知识
    * [📐 合规资料库(可核验)](./compliance/) - 91 份官方归档 + 168 条逐字核验引文 + 机读义务表 + 32 源官方雷达（独立仓库：[`china-data-compliance`](https://github.com/international-explore/china-data-compliance)）
    * [🆔 2024–2026 全球与国内核心法规标识表 (RegID v1.0)](#2024-2026-全球与国内核心法规标识表-regid-v10) - 81 部跨法域规范法规编号、生效里程碑与官方主源
    * [⚖️ 隐私法规](#隐私法规) - 全球及中国主要隐私与数据安全法规收集
    * [🏛️ 重要机构](#隐私组织) - 全球主要隐私相关重要机构和组织
    * [⭐ 隐私白皮书](#相关白皮书) - 隐私保护和数据安全相关白皮书
    * [🔒 隐私创业企业](#隐私创业企业) - 隐私相关创业企业
    * [🏢 大厂隐私中心](#大厂隐私中心) - 各大厂的隐私中心，设计理念和宗旨
    * [🔭 隐私基础概念](./principles.md) - 隐私设计的相关的基础概念、最佳实践、相关模型
    * [📙 隐私基础词汇](./glossary.md) - 隐私相关的一些基础英语简称和单词
    * [🗞️ 历史新闻归档](./news/) - 隐私相关时事新闻按月归档
        * [2023年01月](./news/202301.md) · [02月](./news/202302.md) · [03月](./news/202303.md) · [04月](./news/202304.md) · [05月](./news/202305.md) · [06月](./news/202306.md) · [07月](./news/202307.md) · [08月](./news/202308.md) · [2022全年](./news/2022_ALL.md)
* 技术工具与开源库
    * [🧰 2026 开源隐私与数据安全工具库（105 个实测活跃）](#2026-开源隐私与数据安全工具库105-个实测活跃) - PII 脱敏、合规即代码、PETs、AI/LLM/Agent 安全护栏、数据血缘治理、机密扫描与 SBOM/合规 Schema
    * [🚀 隐私新技术](#隐私新技术) - 隐私相关的新技术，隐私计算、隐私检测等
    * [🔨 工具收集](#相关工具) - 隐私相关的一些工具
    * [📘 相关书籍](#书籍) - 隐私相关书籍推荐
    * [💬 相关公众号](#微信公众号) - 隐私和安全相关公众号
    * [🐾 落地实践](#落地实践) - 不错的落地实践
    * [📎 网站外链](#网站外链) - 隐私相关重要新闻、资源外链

<!-- REGID_TABLE_START -->
## 2024–2026 全球与国内核心法规标识表 (RegID v1.0)

> 为支撑隐私合规工程与策略引擎，本表建立跨法域规范法规标识（`RegID v1.0`，机读全量见 [`compliance/data/global_regid_catalog.json`](./compliance/data/global_regid_catalog.json)，共 **81 部**，2026-12-28 逐条核验）。征求意见稿明确标明未生效，绝不混同现行义务。

| RegID | 法域 | 法规名称 | 官方文号 / 编号 | 生效 / 关键里程碑 | 状态 |
|---|---|---|---|---|---|
| `CN-LAW-PIPL-2021` | CN | [中华人民共和国个人信息保护法](http://www.npc.gov.cn/npc/c2/c30834/202108/t20210820_313088.html) | 中华人民共和国主席令 第91号 | 2021-11-01 | 现行有效 |
| `CN-LAW-DSL-2021` | CN | [中华人民共和国数据安全法](http://www.npc.gov.cn/npc/c2/c30834/202106/t20210610_311888.html) | 中华人民共和国主席令 第84号 | 2021-09-01 | 现行有效 |
| `CN-LAW-CSL-2025` | CN | [全国人民代表大会常务委员会关于修改《中华人民共和国网络安全法》的决定](http://www.npc.gov.cn/npc/c2/c30834/202510/t20251028_449048.html) | 十四届全国人大常委会第十八次会议决定 | 2026-01-01 | 现行有效 |
| `CN-REG-SC-2024-790` | CN | [网络数据安全管理条例](https://www.gov.cn/zhengce/zhengceku/202409/content_6977767.htm) | 中华人民共和国国务院令 第790号 | 2025-01-01 | 现行有效 |
| `CN-NORM-CAC-2025-02` | CN | [人工智能生成合成内容标识办法](https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm) | 国信办通字〔2025〕2号 | 2025-09-01 | 现行有效 |
| `CN-ORDER-CAC-2025-18` | CN | [个人信息保护合规审计管理办法](https://www.cac.gov.cn/2025-02/14/c_1741233507681519.htm) | 国家互联网信息办公室令 第18号 | 2025-05-01 | 现行有效 |
| `CN-ORDER-CAC-2025-19` | CN | [人脸识别技术应用安全管理办法](https://www.cac.gov.cn/2025-03/21/c_1744174262156096.htm) | 国家互联网信息办公室、公安部令 第19号 | 2025-06-01 | 现行有效 |
| `CN-ORDER-CAC-2025-20` | CN | [个人信息出境认证办法](https://www.cac.gov.cn/2025-10/17/c_1762449728720008.htm) | 国家互联网信息办公室、国家市场监督管理总局令 第20号 | 2026-01-01 | 现行有效 |
| `CN-NORM-CAC-2025-IR` | CN | [国家网络安全事件报告管理办法](https://www.cac.gov.cn/2025-09/15/c_1759583017717009.htm) | — | 2025-11-01 | 现行有效 |
| `CN-ORDER-CAC-2026-21` | CN | [人工智能拟人化互动服务管理暂行办法](https://www.cac.gov.cn/2026-04/10/c_1777558395078289.htm) | 国家网信办等五部门令 第21号 | 2026-07-15 | 现行有效 |
| `CN-NORM-CAC-2026-04` | CN | [网络安全标识管理办法](https://www.miit.gov.cn/jgsj/waj/wjfb/art/2026/art_b269dcde9d9d4381b35119b0b1d88f83.html) | 国信办发文〔2026〕4号 | 2026-07-01 | 现行有效 |
| `CN-ORDER-CAC-2026-24` | CN | [网络数据安全风险评估办法](https://www.cac.gov.cn/2026-06/18/c_1783525609815499.htm) | 国家网信办、工信部、公安部令 第24号 | 2026-08-20 | 现行有效 |
| `CN-ORDER-CAC-2026-25` | CN | [小型个人信息处理者个人信息保护简化措施规定](https://www.cac.gov.cn/2026-07/24/c_1786638889704872.htm) | 国家网信办、公安部令 第25号 | 2026-09-01 | 现行有效 |
| `CN-STD-GB46864-2025` | CN | [数据安全技术 电子产品信息清除技术要求](https://www.cac.gov.cn/2025-12/13/c_1767269721368254.htm) | GB 46864-2025 | 2027-01-01（下一节点: 2027-01-01） | 已公布待施行 |
| `CN-NORM-CAC-2026-09` | CN | [分布式数字身份互通互认应用规定](https://www.cac.gov.cn/2026-11/27/c_1797537998148556.htm) | 国信办发文〔2026〕9号 | 2027-03-01（下一节点: 2027-03-01） | 已公布待施行 |
| `CN-GUIDE-TC260-2026-139` | CN | [网络安全标准实践指南——个人信息保护 个人信息识别指南](https://www.tc260.org.cn/tc260/tzgg/202612/1f38ae6dffab47f5b7b3e432f3ceaaaf.shtml) | 网安秘字〔2026〕139号 | 2026-12-10 | 现行有效 |
| `CN-DRAFT-TC260-2026-142` | CN | [网络安全标准实践指南——人工智能生成合成内容标识方法 应用场景 终端智能助手等4项（征求意见稿）](https://www.tc260.org.cn/tc260/tzgg/202612/04ae3d2f4f764f3db3b5380b6ddd810f.shtml) | 网安秘字〔2026〕142号 | 2026-12-25 | 征求意见稿（未生效） |
| `CN-STD-GB45438-2025` | CN | [网络安全技术 人工智能生成合成内容标识方法](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=F32EA2A561F1886CD8D606513512D547) | GB 45438-2025 | 2025-09-01 | 现行有效 |
| `CN-STD-GBT45654-2025` | CN | [网络安全技术 生成式人工智能服务安全基本要求](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=F67D3F376E0A0A0FF5317FB36B32A30A) | GB/T 45654-2025 | 2025-11-01 | 现行有效 |
| `CN-STD-GBT45577-2025` | CN | [数据安全技术 数据安全风险评估方法](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=71923A8E691AC036E819300BEF9FD986) | GB/T 45577-2025 | 2025-11-01 | 现行有效 |
| `CN-GUIDE-TC260-PG-20268A` | CN | [网络安全标准实践指南——人工智能应用安全指引 总则](https://www.tc260.org.cn/tc260/tzgg/202609/ec149159dcb246268eda751eee89967d.shtml) | TC260-PG-20268A / 网安秘字〔2026〕118号 | 2026-09-15 | 现行有效 |
| `CN-GUIDE-TC260-PG-202615A` | CN | [网络安全标准实践指南——座舱数据处理安全要求](https://www.tc260.org.cn/tc260/tzgg/202609/4a537d5ca4d548ec9e2a000bad2e895d.shtml) | TC260-PG-202615A / 网安秘字〔2026〕112号 | 2026-09-15 | 现行有效 |
| `CN-DRAFT-TC260-2026-119` | CN | [网络安全标准实践指南——智能体系统开发安全指南（征求意见稿）](https://www.tc260.org.cn/tc260/tzgg/202609/e5b82ae7aca244d19d36b39575cbb458.shtml) | 网安秘字〔2026〕119号 | 2026-09-18 | 征求意见稿（未生效） |
| `CN-ORDER-CAC-2024-16` | CN | [促进和规范数据跨境流动规定](https://www.cac.gov.cn/2024-03/22/c_1712776611775634.htm) | 国家互联网信息办公室令 第16号 | 2024-03-22 | 现行有效 |
| `CN-ORDER-CAC-2023-15` | CN | [生成式人工智能服务管理暂行办法](https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm) | 国家互联网信息办公室等七部门令 第15号 | 2023-08-15 | 现行有效 |
| `CN-ORDER-MPS-2025-173` | CN | [国家网络身份认证公共服务管理办法](https://www.cac.gov.cn/2025-05/23/c_1749711107835487.htm) | 公安部等六部门令 第173号 | 2025-07-15 | 现行有效 |
| `CN-ORDER-OSCCA-2025-05` | CN | [关键信息基础设施商用密码使用管理规定](https://www.cac.gov.cn/2025-07/01/c_1753083518894995.htm) | 国家密码管理局、国家互联网信息办公室、公安部令 第5号 | 2025-08-01 | 现行有效 |
| `CN-NORM-CAC-2026-02` | CN | [未成年人用户数量巨大和对未成年人群体具有显著影响的网络平台服务提供者认定办法](https://www.cac.gov.cn/2026-02/28/c_1774010730056867.htm) | 国信办发文〔2026〕2号 | 2026-04-01 | 现行有效 |
| `CN-GUIDE-TC260-AIGF-3.0` | CN | [人工智能安全治理框架3.0](https://www.cac.gov.cn/2026-09/14/c_1791137092283345.htm) | — | 2026-09-14 | 现行有效 |
| `EU-REG-2016-0679` | EU | [欧盟通用数据保护条例 (GDPR)](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | CELEX:32016R0679 / Regulation (EU) 2016/679 | 2018-05-25 | 现行有效 |
| `EU-REG-2024-1689` | EU | [欧盟人工智能法案 (EU AI Act)](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) | CELEX:32024R1689 / Regulation (EU) 2024/1689 | 2024-08-01（下一节点: 2027-12-02） | 分阶段施行 |
| `EU-REG-2026-1744` | EU | [欧盟人工智能数字综合修订条例 (Digital Omnibus on AI)](https://eur-lex.europa.eu/eli/reg/2026/1744/oj) | CELEX:32026R1744 / Regulation (EU) 2026/1744 | 2026-07-27（下一节点: 2027-08-02） | 现行有效 |
| `EU-REG-2023-2854` | EU | [欧盟数据法案 (EU Data Act)](https://eur-lex.europa.eu/eli/reg/2023/2854/oj) | CELEX:32023R2854 / Regulation (EU) 2023/2854 | 2025-09-12（下一节点: 2027-01-12） | 现行有效 |
| `EU-DIR-2022-2555` | EU | [欧盟网络与信息系统安全指令 2.0 (NIS2)](https://eur-lex.europa.eu/eli/dir/2022/2555/oj) | CELEX:32022L2555 / Directive (EU) 2022/2555 | 2024-10-17 | 现行有效 |
| `EU-REG-2022-2554` | EU | [欧盟数字运营韧性法案 (DORA)](https://eur-lex.europa.eu/eli/reg/2022/2554/oj) | CELEX:32022R2554 / Regulation (EU) 2022/2554 | 2025-01-17 | 现行有效 |
| `EU-REG-2024-2847` | EU | [欧盟网络韧性法案 (CRA)](https://eur-lex.europa.eu/eli/reg/2024/2847/oj) | CELEX:32024R2847 / Regulation (EU) 2024/2847 | 2024-12-10（下一节点: 2027-12-11） | 分阶段施行 |
| `EU-DRAFT-EDPB-2026-03` | EU | [EDPB 匿名化指南 (02/2026) 与生成式 AI 网页抓取指南 (03/2026)（征求意见稿）](https://www.edpb.europa.eu/documents_en) | EDPB Guidelines 02/2026 & 03/2026 (Public Consultation v1.0) | 2026-07-07 | 征求意见稿（未生效） |
| `EU-REG-2025-2518` | EU | [欧盟 GDPR 跨境执法补充程序条例](https://eur-lex.europa.eu/eli/reg/2025/2518/oj) | CELEX:32025R2518 / Regulation (EU) 2025/2518 | 2026-01-01（下一节点: 2027-04-02） | 已公布待施行 |
| `EU-REG-2025-0327` | EU | [欧盟健康数据空间条例 (EHDS)](https://eur-lex.europa.eu/eli/reg/2025/327/oj) | CELEX:32025R0327 / Regulation (EU) 2025/327 | 2025-03-25（下一节点: 2027-03-26） | 分阶段施行 |
| `EU-REG-2024-1183` | EU | [欧盟数字身份框架条例 (eIDAS 2.0)](https://eur-lex.europa.eu/eli/reg/2024/1183/oj) | CELEX:32024R1183 / Regulation (EU) 2024/1183 | 2024-05-20（下一节点: 2027-12-24） | 分阶段施行 |
| `EU-REG-2022-0868` | EU | [欧盟数据治理法案 (DGA)](https://eur-lex.europa.eu/eli/reg/2022/868/oj) | CELEX:32022R0868 / Regulation (EU) 2022/868 | 2023-09-24 | 现行有效 |
| `EU-REG-2022-2065` | EU | [欧盟数字服务法案 (DSA)](https://eur-lex.europa.eu/eli/reg/2022/2065/oj) | CELEX:32022R2065 / Regulation (EU) 2022/2065 | 2024-02-17 | 现行有效 |
| `UK-ACT-2025-18` | UK | [英国数据（使用与访问）法 2025 (DUAA)](https://www.legislation.gov.uk/ukpga/2025/18/contents) | 2025 c. 18 | 2026-02-05 | 现行有效 |
| `UK-ACT-2018-12` | UK | [英国数据保护法 2018 (DPA 2018)](https://www.legislation.gov.uk/ukpga/2018/12/contents) | 2018 c. 12 | 2018-05-25 | 已修订 |
| `US-CFR-28-202-2025` | US | [美国司法部防止受关注国家获取美国敏感个人数据最终规则](https://www.federalregister.gov/documents/2025/01/08/2024-31486/preventing-access-to-us-sensitive-personal-data-and-government-related-data-by-countries-of-concern) | 28 CFR Part 202 / 90 FR 1636 / Doc 2024-31486 | 2025-04-08 | 现行有效 |
| `US-CFR-16-312-2025` | US | [美国 FTC 儿童在线隐私保护规则 2025 修订版 (COPPA)](https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule) | 16 CFR Part 312 / 90 FR 16918 / Doc 2025-05904 | 2025-06-23 | 现行有效 |
| `US-NIST-AI-100-1` | US | [NIST 人工智能风险管理框架 1.0 (AI RMF 1.0)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) | NIST AI 100-1 | 2023-01-26 | 现行有效 |
| `US-NIST-AI-600-1` | US | [NIST 生成式人工智能风险轮廓](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) | NIST AI 600-1 | 2024-07-26 | 现行有效 |
| `US-NIST-CSWP-40` | US | [NIST 隐私框架 1.1 版](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.40.pdf) | NIST CSWP 40 | 2026-12-08 | 现行有效 |
| `US-CA-CPPA-2026` | US-CA | [加州隐私保护局 CCPA 最终条例（ADMT、风险评估与网络安全审计）](https://cppa.ca.gov/regulations/) | 11 CCR Div. 6 (2025 Final Rulemaking: ADMT, Risk Assessments, Cybersecurity Audits) | 2026-01-01（下一节点: 2027-01-01） | 分阶段施行 |
| `US-CA-ACT-SB362` | US-CA | [加州删除法案 (SB 362 / DROP 一站式数据经纪商删除平台)](https://cppa.ca.gov/data_broker_registry/) | SB 362 (Cal. Civ. Code § 1798.99.80 et seq.) — Delete Act & DROP | 2024-01-01（下一节点: 2028-01-01） | 现行有效 |
| `US-CO-ACT-SB26-189` | US-CO | [科罗拉多州自动化决策技术法案 (SB26-189，替代 SB24-205)](https://leg.colorado.gov/bills/sb26-189) | SB26-189 (Ch. 131, 2026 Session Laws; repeals & reenacts SB24-205) | 2027-01-01（下一节点: 2027-01-01） | 已公布待施行 |
| `US-DE-CODE-12D` | US-DE | [特拉华州个人数据隐私法 (DPDPA)](https://delcode.delaware.gov/title6/c012d/index.html) | Del. Code tit. 6, Ch. 12D (84 Del. Laws, c. 197 / HB 154) | 2025-01-01 | 现行有效 |
| `US-FL-STAT-501` | US-FL | [佛罗里达州数字权利法案 (FDBR)](https://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0500-0599/0501/0501PartVContentsIndex.html) | Fla. Stat. § 501.701 et seq. (Ch. 2023-201 / SB 262) | 2024-07-01 | 现行有效 |
| `US-IA-CODE-715D` | US-IA | [爱荷华州消费者数据保护法 (ICDPA)](https://www.legis.iowa.gov/docs/code/715D.pdf) | Iowa Code Ch. 715D (SF 262) | 2025-01-01 | 现行有效 |
| `US-IN-CODE-24-15` | US-IN | [印第安纳州消费者数据保护法 (INCDPA)](https://iga.in.gov/ic/2025/Title_24/Article_15/Chapter_1.pdf) | Ind. Code Art. 24-15 (SB 5, 2023) | 2026-01-01 | 现行有效 |
| `US-KY-ACT-2024-72` | US-KY | [肯塔基州消费者数据保护法 (KCDPA)](https://apps.legislature.ky.gov/record/24rs/hb15.html) | Acts Ch. 72 (2024 HB 15) / KRS § 367.3611 et seq. | 2026-01-01 | 现行有效 |
| `US-MD-CH-2024-455` | US-MD | [马里兰州在线数据隐私法 (MODPA)](https://mgaleg.maryland.gov/mgawebsite/Legislation/Details/sb0541?ys=2024RS) | Md. Code, Com. Law § 14-4701 et seq. (Ch. 455 / SB 541) | 2025-10-01 | 现行有效 |
| `US-MN-STAT-325M` | US-MN | [明尼苏达州消费者数据隐私法 (MCDPA)](https://www.revisor.mn.gov/statutes/cite/325M.10) | Minn. Stat. §§ 325M.10–325M.21 (2024 c. 121 art. 5) | 2025-07-31 | 现行有效 |
| `US-NE-STAT-87` | US-NE | [内布拉斯加州数据隐私法 (NDPA)](https://nebraskalegislature.gov/laws/statutes.php?statute=87-1101) | Neb. Rev. Stat. § 87-1101 et seq. (Laws 2024, LB1074) | 2025-01-01 | 现行有效 |
| `US-NH-RSA-507H` | US-NH | [新罕布什尔州隐私法 (NHPA)](https://gc.nh.gov/rsa/html/NHTOC/NHTOC-LII-507-H.htm) | N.H. Rev. Stat. Ann. Ch. 507-H (SB 255) | 2025-01-01 | 现行有效 |
| `US-NJ-PL-2023-266` | US-NJ | [新泽西州数据隐私法 (NJDPA)](https://pub.njleg.state.nj.us/Bills/2022/PL23/266_.PDF) | P.L. 2023, c. 266 / N.J. Stat. Ann. § 56:8-166.4 et seq. (S332) | 2025-01-15 | 现行有效 |
| `US-RI-LAW-6-48.1` | US-RI | [罗德岛州数据透明度与隐私保护法 (RIDTPPA)](https://webserver.rilegislature.gov/Statutes/TITLE6/6-48.1/INDEX.htm) | R.I. Gen. Laws Ch. 6-48.1 (P.L. 2024, ch. 430 & 453) | 2026-01-01 | 现行有效 |
| `US-TN-PC-2023-408` | US-TN | [田纳西州信息保护法 (TIPA)](https://publications.tnsosfiles.com/acts/113/pub/pc0408.pdf) | Public Chapter 408 (2023) / Tenn. Code Ann. § 47-18-3201 et seq. | 2025-07-01 | 现行有效 |
| `US-TX-STAT-541` | US-TX | [德克萨斯州数据隐私与安全法 (TDPSA)](https://statutes.capitol.texas.gov/Docs/BC/htm/BC.541.htm) | Tex. Bus. & Com. Code Ch. 541 (88R HB 4) | 2024-07-01 | 现行有效 |
| `US-TX-ACT-HB149` | US-TX | [德克萨斯州负责任人工智能治理法 (TRAIGA)](https://capitol.texas.gov/BillLookup/History.aspx?LegSess=89R&Bill=HB149) | 89th Leg. (R) HB 149 / Tex. Bus. & Com. Code Ch. 552 | 2026-01-01 | 现行有效 |
| `SG-IMDA-AIGF-AGENTIC-2026` | SG | [新加坡智能体人工智能治理示范框架](https://www.imda.gov.sg/about-imda/emerging-technologies-and-research/artificial-intelligence) | Model AI Governance Framework for Agentic AI (2026) | 2026-01-22 | 现行有效 |
| `SG-ACT-PDPA-2012` | SG | [新加坡个人数据保护法 (PDPA)](https://sso.agc.gov.sg/Act/PDPA2012) | Act 26 of 2012 (2020 Revised Edition) | 2014-07-02 | 现行有效 |
| `VN-LAW-91-2025` | VN | [越南个人数据保护法 (91/2025/QH15)](https://vanban.bocongan.gov.vn/co-so-du-lieu-van-ban/luat-bao-ve-du-lieu-ca-nhan-1753688803) | Law No. 91/2025/QH15 (Luật Bảo vệ dữ liệu cá nhân) | 2026-01-01 | 现行有效 |
| `VN-LAW-71-2025` | VN | [越南数字技术产业法 (71/2025/QH15，含 AI 治理框架)](https://stp.dienbien.gov.vn/THONG_BAO_AND/View/?UserKey=Nhung-noi-dung-co-ban-cua-Luat-Cong-nghiep-cong-nghe-so-2025) | Law No. 71/2025/QH15 (Luật Công nghiệp công nghệ số) | 2026-01-01 | 现行有效 |
| `MY-ACT-PDPA-A1727` | MY | [马来西亚个人数据保护（修正）法 2024 (Act A1727)](https://www.pdp.gov.my/wp-content/uploads/2024/11/Act-A1727.pdf) | Act A1727 — Personal Data Protection (Amendment) Act 2024 | 2025-01-01 | 现行有效 |
| `IN-RULE-DPDP-2025` | IN | [印度数字个人数据保护法 2023 及实施细则 2025](https://www.meity.gov.in/data-protection-framework) | DPDP Act, 2023 (Act No. 22 of 2023) & DPDP Rules, 2025 | 2025-11-14（下一节点: 2027-05-14） | 分阶段施行 |
| `JP-ACT-AI-2025` | JP | [日本人工智能相关技术研发及利用促进法](https://www8.cao.go.jp/cstp/ai/ai_act/ai_act.html) | Act No. 53 of 2025 (令和7年法律第53号) | 2025-09-01 | 现行有效 |
| `JP-ACT-APPI-2026` | JP | [日本 2026 年修订个人信息保护法 (令和8年法律第56号)](https://www.ppc.go.jp/personalinfo/legal/r8kaiseihogohou/) | Act No. 56 of 2026 (令和8年法律第56号) | 2026-07-17（下一节点: 2028-07-17） | 已公布待施行 |
| `KR-ACT-AI-2025` | KR | [韩国人工智能基本法](https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=268543) | Act No. 20676 (법률 제20676호, 2025.1.21.) | 2026-01-22 | 现行有效 |
| `KR-ACT-PIPA-2023` | KR | [韩国个人信息保护法 2023 修订版 (含自动化决策权与数据可携带权)](https://www.law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1029334889) | Act No. 19234 (개인정보 보호법, Art. 37-2 Automated Decisions) | 2024-03-15 | 现行有效 |
| `AU-ACT-PRIVACY-2024` | AU | [澳大利亚隐私及其他立法修正案 2024](https://www.legislation.gov.au/C2024A00128/asmade/text) | No. 128, 2024 (C2024A00128) | 2024-12-10 | 现行有效 |
| `ISO-IEC-27701-2025` | ISO | [隐私信息管理体系——要求与指南（2025 独立版）](https://www.iso.org/standard/85819.html) | ISO/IEC 27701:2025 | 2025-10 | 现行有效 |
| `ISO-IEC-42001-2023` | ISO | [信息技术 人工智能 管理体系 (AIMS)](https://www.iso.org/standard/81230.html) | ISO/IEC 42001:2023 | 2023-12 | 现行有效 |
| `ISO-IEC-27018-2025` | ISO | [公有云 PII 处理者保护实践指南（2025 第三版）](https://www.iso.org/standard/27018) | ISO/IEC 27018:2025 | 2025-08-26 | 现行有效 |
| `ISO-IEC-42005-2025` | ISO | [信息技术 人工智能 人工智能系统影响评估](https://www.iso.org/standard/42005) | ISO/IEC 42005:2025 | 2025-05 | 现行有效 |
<!-- REGID_TABLE_END -->



## 隐私法规

### 全球法规查询
* [data protection laws around the world](https://www.dlapiperdataprotection.com/) 全球隐私保护法规查询 - [handbook pdf 下载](./files/whitepaper/2022-Data-Protection-United-States%20.pdf)
* [Map of the level of data protection](https://www.cnil.fr/en/data-protection-around-the-world) CNIL的全球隐私法规库
* [IAPP Global Privacy Laws](https://iapp.org/resources/global-privacy-directory/) IAPP的全球隐私法规库
* [IAPP 全球隐私地图](./files/assets/IAPP_全球隐私地图.pdf) 隐私权利、企业责任等进行了全球整合
* [中国数据安全法律法规下载包](./files/assets/中国数据安全法律法规政策文件.zip)  127个国内相关法规

### 重要海外法规
* [GDPR](https://gdpr-info.eu/) - 欧盟隐私法规，也是全球隐私的标杆法规，颁布于2016年 | [GDPR中文PDF](./files/laws/欧盟《通用数据保护条例》GDPR-高质量译文(全)%20.pdf)  | [awesome GDPR](https://github.com/bakke92/awesome-gdpr#readme)
* [CCPA](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=201720180AB375) - 加州消费者隐私保护法规，是美国隐私保护的代表法规，颁布于2018年
* [COPPA](https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa) - 在线儿童隐私保护法案 （GDPR、CCPA、COPPA是之前全球罚款TOP3）
* [LGPD](https://www.gov.br/cidadania/pt-br/acesso-a-informacao/lgpd) - 巴西隐私保护法，整体效仿GDPR，生效与2020年 | [LGPD中文PDF](./files/laws/巴西通用数据保护法_译文.pdf) | [政府工具包](https://www.gov.br/governodigital/pt-br/governanca-de-dados/guias-operacionais-para-adequacao-a-lgpd)
* [PPC](https://www.ppc.go.jp/en/legal/) | [APPI](https://www.cas.go.jp/jp/seisaku/hourei/data/APPI.pdf)  - 日本的隐私保护法，2020年更新
* [PDL](http://publication.pravo.gov.ru/Document/View/0001202012300044) | 俄罗斯的隐私保护法，2020年更新
* [DPDP Act 2023 & Rules 2025](https://www.meity.gov.in/data-protection-framework) | 印度数字个人数据保护法（2023 年生效，2025-11-14 发布实施细则，取代早期 PDPB 草案）
* [PDPA](https://www.pdpc.gov.sg/Overview-of-PDPA/The-Legislation/Personal-Data-Protection-Act) - 新加坡的个人隐私保护法
* [PoPIA](https://inforegulator.org.za/) - 南非的隐私保护法（Information Regulator 官方门户）
* [HIPAA](https://www.hhs.gov/hipaa/index.html)- 美国针对医疗和保险行业的隐私保障法规，于1996颁布 | [developers guide](https://github.com/truevault/hipaa-compliance-developers-guide)
* [ADPPA](https://thehill.com/policy/technology/3522026-why-a-bipartisan-data-privacy-proposal-faces-an-uphill-battle/)- 美国数据隐私和保护法案，20220606发布草案
* [FERPA](https://www2.ed.gov/policy/gen/guid/fpco/ferpa/index.html) - 家庭教育隐私保护的法案
* [Privacy Act 1988 (2024 修正)](https://www.oaic.gov.au/privacy/the-privacy-act) - 澳大利亚隐私法案（[2024 隐私及其他立法修正案 C2024A00128](https://www.legislation.gov.au/C2024A00128/asmade/text)）
* [PDPA](https://thainetizen.org/wp-content/uploads/2019/11/thailand-personal-data-protection-act-2019-en.pdf) - 泰国个人数据保护法，20220607生效

### 重要国内法规和条例

> 本节只列骨架与施行日。**逐条的义务、门槛、期限与原文归档见 [合规资料库](./compliance/)** —— 那里每条事实都附来源原文的逐字引文,并由脚本校验。

**法律**
* [《中华人民共和国个人信息保护法》- 2021/11/01 施行](http://www.npc.gov.cn/npc/c2/c30834/202108/t20210820_313088.html) | [个保法十大亮点](https://mp.weixin.qq.com/s/EOEYNAeG5Cxq3e3G4Mk87g) | [个保法专家解读](https://mp.weixin.qq.com/s/8-CTTz2Iv4bOlCbPbvNl5w)
* [《中华人民共和国数据安全法》- 2021/09/01 施行](http://www.npc.gov.cn/npc/c2/c30834/202106/t20210610_311888.html) | [数据安全法解读](http://www.cac.gov.cn/2021-06/15/c_1625341228851523.htm)
* [《中华人民共和国网络安全法》- 2017/06/01 施行](http://www.cac.gov.cn/2016-11/07/c_1119867116.htm) | [网信办解读](http://www.cac.gov.cn/2020-05/03/c_1590051734208776.htm)
  * ⚠️ **已首次修订,修订后自 2026/01/01 起施行**:[全国人大常委会关于修改《网络安全法》的决定(2025/10/28 通过)](http://www.npc.gov.cn/npc/c2/c30834/202510/t20251028_449048.html) —— 大幅提高罚则并新增人工智能条款。引用条文前请确认用的是修订后版本。

**行政法规**
* [《网络数据安全管理条例》- 2025/01/01 施行](https://www.gov.cn/zhengce/zhengceku/202409/content_6977767.htm)(国令第790号,9 章 64 条) | [一图读懂](https://www.news.cn/politics/20250103/80230ae019b04809b6599ec6bf6061fb/c.html)
  * 三个日期别混:2024/08/30 国务院常务会议通过、2024/09/24 总理签署、2024/09/30 公布。
  * 注意:此前本清单列的 2021/11/14 版本是**征求意见稿**,不是条例本身。
* [《关键信息基础设施安全保护条例》- 2021/09/01 施行](http://www.gov.cn/zhengce/content/2021-08/17/content_5631671.htm) | [官方答记者问](https://mp.weixin.qq.com/s/7epChMnwiZU3mUV_dGawqA)
* [《未成年人网络保护条例》- 2024/01/01 施行](https://www.cac.gov.cn/2023-10/24/c_1699806932316206.htm) —— 处理未成年人个人信息须**每年**开展合规审计并报送网信部门。

**数据出境(三条路径)**
* [《促进和规范数据跨境流动规定》- 2024/03/22 公布即施行](https://www.cac.gov.cn/2024-03/22/c_1712776611775634.htm)(令第16号)—— 放宽条件、收窄安评范围,确立免申报情形与自贸区负面清单。
* [《数据出境安全评估办法》- 2022/09/01 施行](https://www.cac.gov.cn/2022-07/07/c_1658811536396503.htm)(令第11号)| [答记者问](https://www.cac.gov.cn/2022-07/07/c_1658811536800962.htm)
  * ⚠️ 评估结果有效期**已由 2 年延长为 3 年**(2024 年规定第九条);仍按办法原文的 2 年执行会出错。
* [《个人信息出境标准合同办法》- 2023/06/01 施行](https://www.cac.gov.cn/2023-02/24/c_1678884830036813.htm)(令第13号)| [答记者问](https://www.cac.gov.cn/2023-02/24/c_1678884829601935.htm)
* [《个人信息出境认证办法》- 2026/01/01 施行](https://www.cac.gov.cn/2025-10/17/c_1762449728720008.htm)(令第20号)—— 认证路径的正式上位依据;证书 3 年有效,**仅 3 家**备案机构可受理。
* [各地省级网信部门受理申报/备案的联系方式](https://www.cac.gov.cn/2023-11/03/c_1700672263791309.htm)(32 家)
* 官方政策问答(最贴近实务的解释,持续更新):[2025/04](https://www.cac.gov.cn/2025-04/09/c_1745906286623776.htm) · [2025/10](https://www.cac.gov.cn/2025-10/31/c_1763633376984070.htm) · [2026/01](https://www.cac.gov.cn/2026-01/30/c_1771505108953002.htm) · [2026/07](https://www.cac.gov.cn/2026-07/24/c_1786638883119336.htm) · [2026/09](https://www.cac.gov.cn/2026-09/11/c_1790876549989064.htm)

**合规审计与负责人**
* [《个人信息保护合规审计管理办法》- 2025/05/01 施行](https://www.cac.gov.cn/2025-02/14/c_1741233507681519.htm)(令第18号)| [实施答记者问](https://www.cac.gov.cn/2025-05/27/c_1750056480898746.htm)
  * 处理超 1000 万人每两年至少一次;100 万–1000 万每三或四年;不超 100 万每五年([2026/04 政策问答](https://www.cac.gov.cn/2026-04/29/c_1779200509387274.htm))。
* [《关于开展个人信息保护负责人信息报送工作的公告》- 2025/07/18](https://www.cac.gov.cn/2025-07/18/c_1754553420421538.htm) —— 处理 100 万人以上须在 30 个工作日内向**设区的市级**网信部门报送;存量截止 2025/08/29。
* [《网络数据安全风险评估办法》- 2026/08/20 施行](https://www.cac.gov.cn/2026-06/18/c_1783525609815499.htm)(令第24号全文已归档) —— 重要数据处理者年度风评完成后 **20 个工作日**内报送。
* [《小型个人信息处理者个人信息保护简化措施规定》- 2026/09/01 施行](https://www.cac.gov.cn/2026-07/24/c_1786638889704872.htm)(令第25号) —— 落实 PIPL 第 62 条，提供小型处理者告知、影响评估与审计简化机制。
* 通过认证的审计专业机构名单:[第一批 13 家(2025/10)](https://www.cac.gov.cn/2025-10/21/c_1762768277043600.htm) · [第二批 14 家(2026/03)](https://www.cac.gov.cn/2026-03/26/c_1776261043648542.htm) · [第三批 21 家(2026/10)](https://www.cac.gov.cn/2026-10/28/c_1794942554784626.htm)

**人工智能与新兴技术**
* [《生成式人工智能服务管理暂行办法》- 2023/08/15 施行](https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm)(七部门令第15号)—— 通过 API 等**可编程接口**对外提供即落入「提供者」;未向境内公众提供则不适用。
* [《人工智能生成合成内容标识办法》- 2025/09/01 施行](https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm)(国信办通字〔2025〕2号)—— 明确显式与隐式元数据标识义务。
* [《人工智能拟人化互动服务管理暂行办法》- 2026/07/15 施行](https://www.cac.gov.cn/2026-04/10/c_1777558395078289.htm)(五部门令第21号)—— 针对陪伴/拟人化 AI 的防沉迷、未成年人保护与对话隔离规范。
* [《国家网络安全事件报告管理办法》- 2025/11/01 施行](https://www.cac.gov.cn/2025-09/15/c_1759583017717009.htm) —— 确立 1h / 4h / 24h 分级报告时限与事后 30 日总结机制。
* [《分布式数字身份互通互认应用规定》- 2027/03/01 施行](https://www.cac.gov.cn/2026-11/27/c_1797537998148556.htm)(国信办发文〔2026〕9号，待施行)—— 十一部门联合发布 DID 凭证互认与最小披露规则。
* [TC260《人工智能安全治理框架 3.0》- 2026/09/14 发布](https://www.cac.gov.cn/2026-09/14/c_1791137092283345.htm) · [TC260《个人信息识别指南》- 2026/12/10](https://www.tc260.org.cn/tc260/tzgg/202612/1f38ae6dffab47f5b7b3e432f3ceaaaf.shtml)(网安秘字〔2026〕139号)
* [《人脸识别技术应用安全管理办法》- 2025/06/01 施行](https://www.cac.gov.cn/2025-03/21/c_1744174262156096.htm)(令第19号)—— 人脸信息原则上须**存储于设备内**、不得经互联网外传;存储达 10 万人须向省级以上网信部门备案。
* [《互联网信息服务算法推荐管理规定》- 2022/03/01 施行](https://www.cac.gov.cn/2022-01/04/c_1642894606364259.htm) —— 上线后 **10 个工作日**内备案,备案编号须在显著位置公示。
* [《互联网信息服务深度合成管理规定》- 2023/01/10 施行](https://www.cac.gov.cn/2022-12/11/c_1672221949318230.htm) —— AI 生成内容标识义务。

**审查与行业**
* [《网络安全审查办法》- 2022/02/15 施行](http://www.cac.gov.cn/2022-01/04/c_1642894602182845.htm) | [官方答记者问](https://mp.weixin.qq.com/s/Avfc4EbEAEKkuo0CTDH7sQ) —— 掌握超 100 万用户个人信息的网络平台运营者**赴国外上市**须申报审查。
* [《汽车数据安全管理若干规定(试行)》- 2021/10/01 施行](https://www.cac.gov.cn/2021-08/20/c_1631049984897667.htm) —— 涉个人信息主体**超 10 万人即属重要数据**(比通用口径低两个数量级);每年 12 月 15 日前报送。
* [《金融信息服务数据分类分级指南》- 2026/06/13 发布](https://www.cac.gov.cn/2026-06/13/c_1782919789934988.htm)(国信办通字〔2026〕2号)—— 四级分级 + 3/9/67 三层分类,六部门联合。

**国家标准**
* [GB/T 43697-2024《数据安全技术 数据分类分级规则》- 2024/10/01 实施](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=F0C385EDC38CBF277AEC021F23126ADE)
* [GB/T 35273-2020《信息安全技术 个人信息安全规范》](https://openstd.samr.gov.cn/bzgk/gb/newGbInfo?hcno=4568F276E0F8346EB0FBA097AA0CE05E) —— ⚠️ 据个保国标体系(2025版)标注为「修订中(草案)」,不宜作长期基线。
* 按用途对号入座的完整国标清单(PIPIA / 敏感个人信息 / 自动化决策 / 出境认证 / App 自测)见 [合规资料库 02](./compliance/docs/02-国家标准与TC260实践指南.md)

### 隐私相关领域法规/条例
  #### 跨境相关
   * [信安标委《个人信息跨境处理活动安全认证规范V2.0（征求意见稿）》发布 - 2022/11/08](https://www.tc260.org.cn/front/postDetail.html?id=20221108180519)
   * [国家互联网信息办公室发布《数据出境安全评估申报指南（第一版）》-2022/08/23](http://www.cac.gov.cn/2022-08/31/c_1663568169996202.htm)
   * [《数据出境安全评估办法》- 2022/07/07](http://www.gov.cn/zhengce/zhengceku/2022-07/08/content_5699851.htm) 数据出境必看，大厂数据出境申报指南
   * [个人信息跨境处理活动安全认证规范 - 2022/06](https://www.tc260.org.cn/front/postDetail.html?id=20220624175016) 标准委员会出的，主要针对个人信息跨境处理的原则
   * [《个人信息出境标准合同规定》- 2022/06/30](http://www.moj.gov.cn/pub/sfbgw/lfyjzj/lflfyjzj/202206/t20220630_458805.html) 中国个人信息出境的SCC，适合小厂，[参考](https://github.com/international-explore/awesome-privacy-chinese/blob/main/news/202206.md#%E4%B8%AA%E4%BA%BA%E4%BF%A1%E6%81%AF%E5%87%BA%E5%A2%83%E6%A0%87%E5%87%86%E5%90%88%E5%90%8C%E8%A7%84%E5%AE%9A%E5%BE%81%E6%B1%82%E6%84%8F%E8%A7%81%E7%A8%BF) 和 [官方答疑](https://mp.weixin.qq.com/s/I_8CoXlwvIAv4vdWQLANZw)
   * [《数据出境安全评估办法》-2021/10/29](http://www.moj.gov.cn/pub/sfbgw/lfyjzj/lflfyjzj/202110/t20211029_440268.html)
   * [《数据安全法》- 2021/09/01](http://www.npc.gov.cn/npc/c30834/202106/7c9af12f51334a73b56d7938f99a788a.shtml) | 十一条关于数据跨境安全
   * [《信息安全技术 个人信息安全规范》（GB/T 35273-2020）- 2020/10/01](https://openstd.samr.gov.cn/bzgk/gb/newGbInfo?hcno=4568F276E0F8346EB0FBA097AA0CE05E) | 9.8 节涉及跨境规则（注：个保国标体系 2025 版标注其处于修订草案阶段）
   * [《海南自由贸易港建设总体方案》- 2020/06/01](http://www.gov.cn/zhengce/2020-06/01/content_5516608.htm) | 国务院文件，2025年前便利数据跨境传输，上海自贸规定类似
   * [《网络安全法》- 2017/06/01](http://www.cac.gov.cn/2016-11/07/c_1119867116.htm) | 十二条和三十七条牵涉出境
   * [《澄清域外合法使用数据法案》- CLOUD 法案](https://www.congress.gov/bill/115th-congress/house-bill/4943) | 美国政府授权执法机构可以调取境外存储信息
   * [《隐私盾协议》-EU-US Privacy Shield](https://www.privacyshield.gov/welcome) | 2016年安全港协议失效后，欧盟和美国采用的跨境协议，2020时效
   * [《安全港协议》-Safe Harbor](https://www.ftc.gov/news-events/news/public-statements/useu-safe-harbor-agreement-what-it-what-it-says-about-future-cross-border-data-protection) | 2000年美国与欧盟的跨境协议，2015斯诺登时间后被判无效
   * [新加坡 PDPA](https://www.pdpc.gov.sg/Overview-of-PDPA/The-Legislation/Personal-Data-Protection-Act) | 出境到第三国需要签订合同
   * [日本 APPI](https://www.cas.go.jp/jp/seisaku/hourei/data/APPI.pdf) | 提出了“基于信任的数据自由流通-DFFT”机制
   * [俄罗斯 PDL](http://publication.pravo.gov.ru/Document/View/0001202012300044) | 公民个人数据必须本地化存储
   * [印度 DPDP Act 2023 & Rules 2025](https://www.meity.gov.in/data-protection-framework) | 取代早期 2018 PDPB 草案，2025-11-14 发布实施细则，确立跨境负面清单机制
   * [巴西 LGDP + 《中央银行条例》](https://www.gov.br/cidadania/pt-br/acesso-a-informacao/lgpd) | 推行本地化，但技术条件不满足，推荐金融机构使用境内数据库



  #### 汽车出行行业
  * [UN/WP.29 R155 - 汽车信息安全](https://unece.org/transport/documents/2021/03/standards/un-regulation-no-155-cyber-security-and-cyber-security) R155是全球第一个汽车信息安全强制法规
  * [GB/T 42017-2022 - 网络预约汽车服务数据安全要求](https://www.tc260.org.cn/file/2020-11-10/d7f8726e-d793-4ac2-8a5e-1a2ae701dd66.pdf) 国内网约车数据安全指南，20230501生效
  * [GB/T 42871-2022 - 汽车数据处理安全要求](https://openstd.samr.gov.cn/bzgk/gb/newGbInfo?hcno=4D3C5BB193E079AD54294E5845749B8F) 国内汽车数据处理安全要求，[相关解释参考](./files/assets/汽车数据处理安全要求图片.jpeg)
  * [《汽车数据安全管理若干规定》 - 2021/10/01](http://www.cac.gov.cn/2021-08/20/c_1631049984897667.htm) | [官方答记者问](https://mp.weixin.qq.com/s/rxL7pUJV3P7sGAFqdjTZoA)
  * [《汽车数据安全若干问题合规实践指南》 - 2023/01/30](https://mp.weixin.qq.com/s/cSudQQ8WpPDgOCwa3JdOkQ) | [官微介绍](https://mp.weixin.qq.com/s/cSudQQ8WpPDgOCwa3JdOkQ)

  #### 数据分级相关法规
  * [《GB/T 35273-2020 个人信息安全规范》](https://openstd.samr.gov.cn/bzgk/gb/newGbInfo?hcno=4568F276E0F8346EB0FBA097AA0CE05E) | 分为个人信息PII和个人敏感信息SPII
  * [《GB/T 38667-2020 大数据数据分类指南》](https://openstd.samr.gov.cn/bzgk/gb/newGbInfo?hcno=2C4F3A4EC9FFBC80ED85FE4C3C250AA6) | 高敏感、低敏感和不敏感
  * [《TC260-PG-20212A 网络数据分类指引》](https://www.tc260.org.cn/upload/2021-09-30/1633014582064034019.pdf) | 多维度：核心数据、重要数据、一般数据（又分四级）
  * [《JR/T 0197-2020 金融数据安全分级指南》](https://std.samr.gov.cn/hb/search/stdHBDetailed?id=B081D125A6762DB8E05397BE0A0A5EA7) | 五级四个影响对象：国家安全、公众权益、个人隐私、企业权益
  * [《JR/T 0158-2018 证券期货数据分级指南》](http://www.sse.com.cn/lawandrules/regulations/csrcannoun/c/c_20181018_4657878.shtml) | 分为四级：极高、高、中、低
  * [《GB/T 39725-2020 健康医疗数据安全指南》](https://openstd.samr.gov.cn/bzgk/gb/newGbInfo?hcno=239351905E7B62A7DF537856738247CE) | 六类数据分五级
  * [《工业数据分类分级指南》-工信部2020](http://www.gov.cn/zhengce/zhengceku/2020-03/07/content_5488251.htm) | 七个域，分为三级
  * [YD/T 3813-2020 《电信数据分类分级》](https://m.freebz.net/hangye/154063.html) | 八类数据，分四级
  * [DB33/T 2351-2131 浙江省分类分级标准](https://www.zj.gov.cn/art/2021/7/23/art_1229514438_59123317.html) | 四个维度、四个级别
  * [DB52/T 1123-2016 贵州数据分类指南](https://std.samr.gov.cn/db/search/stdDBDetailed?id=91D99E4D58EF2E24E05397BE0A0A3A10) | 三个主题，三个级别：非敏感，涉及用户隐私，涉及国家秘密。
  * [DB3301/T 0322.3-2020 杭州分类分级](https://dbba.sacinfo.org.cn/attachment/downloadStdFile?pk=250c6fa6bdefdde27a7162afcfe1ad4eb35bc072841bc9d22b65a15009060b28) | 四个类别：公开数据、一般敏感、高度敏感、极度敏感。
  * [DB2201/T 17-2020 长春分类分级](https://std.samr.gov.cn/db/search/stdDBDetailed?id=D7F324B99ECCE20EE05397BE0A0A54CC) | 三个层次：一般数据、一般敏感数据、高度敏感数据。

  #### 关键基础设施相关
  * [中国 GB/T 39204-2022《信息安全技术 关键信息基础设施安全保护要求》](https://std.samr.gov.cn//gb/search/gbDetailed?id=EC5E3D1483365849E05397BE0A0A97C8) 分析识别、安全防护、检测评估、监测预警、主动防御、事件处置6个方面
  * [美国 2020 NIST CSF《改善关键基础设施网络安全的框架》](https://www.gsa.gov/technology/technology-products-services/it-security/nist-cybersecurity-framework-csf) Identify、Protect、Detect、Respond、Recover五个方面
  * [欧洲 2014 ENISA 《Technical Guidelines for the implementation of minimum security measures for Digital Service Providers》](https://www.enisa.europa.eu/publications/minimum-security-measures-for-digital-service-providers) 《数字服务提供商实施最低安全控制措施技术指南》


  #### 生物信息相关
  * [BIPA - Biometric Information Privacy Act](https://www.ilga.gov/legislation/ilcs/ilcs3.asp?ActID=3004&ChapterID=57) 生物信息隐私法案
  * [44 GPA，关于面部识别个人数据框架](https://globalprivacyassembly.org/wp-content/uploads/2022/11/15.1.c.Resolution-on-Principles-and-Expectations-for-the-Appropriate-Use-of-Personal-Information-in-Facial-Recognition-Technolog.pdf) 参考具体[6条原则](https://github.com/international-explore/awesome-privacy-chinese/blob/main/principles.md#44%E5%B1%8A%E9%9A%90%E7%A7%81%E5%A4%A7%E4%BC%9A-%E9%9D%A2%E9%83%A8%E8%AF%86%E5%88%AB%E6%95%B0%E6%8D%AE%E5%A4%84%E7%90%86%E6%A1%86%E6%9E%B6)
  * [FTC 人脸数据使用最佳实践](./files/assets/美国FTC报告-人脸最佳实践.pdf) 提出了三个基本原则，参考[隐私原则](https://github.com/international-explore/awesome-privacy-chinese/blob/main/principles.md)

  #### 儿童隐私相关
  * [COPPA - children's online privacy protection rule](https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa) - FTC的儿童隐私保护法规
  * [43 GPA 关于儿童数字权利的决议](https://globalprivacyassembly.org/wp-content/uploads/2021/10/20211025-GPA-Resolution-Childrens-Digital-Rights-Final-Adopted.pdf)

  #### 算法人工智能相关
  * [欧盟《人工智能法案》EU AI Act (Regulation (EU) 2024/1689)](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) | 2024-08-01 生效，2026-07-27 经 [Digital Omnibus on AI (Regulation (EU) 2026/1744)](https://eur-lex.europa.eu/eli/reg/2026/1744/oj) 修订分阶段期限
  * [《互联网信息服务算法推荐管理规定》 - 2022/03/01](http://www.cac.gov.cn/2022-01/04/c_1642894606364259.htm) | [官方解读](https://mp.weixin.qq.com/s/z6lPpeZ5RJXAeMjo7l2NGA)
  * [《互联网信息服务深度合成管理规定》 - 2022/12/11](https://mp.weixin.qq.com/s/smtBcuXZzC6K1QYp90lCCA) | [官方答记者问](https://mp.weixin.qq.com/s/qFWNV52YoiVYqQSecOEyCQ)

  #### 推荐数字广告相关
  * [欧洲《数字市场法案》(DMA) - Regulation (EU) 2022/1925](https://eur-lex.europa.eu/eli/reg/2022/1925/oj)
  * [欧洲《数字服务法案》(DSA) - Regulation (EU) 2022/2065](https://eur-lex.europa.eu/eli/reg/2022/2065/oj)
  * [英国《Privacy and Electronic Communications Regulations PECR》](https://ico.org.uk/for-organisations/guide-to-pecr/what-are-pecr/) | [ICO direct-marketing-guidance](https://ico.org.uk/media/1555/direct-marketing-guidance.pdf)

  #### 隐私计算相关
  * [IEEE SA P3117 首个隐私计算互联互通标准 - 2022-06](https://sagroups.ieee.org/3117/) 信通院牵头，旨在打破计算孤岛，实现互联互通


  #### 各地数字经济相关
* **整体纲要**：
    * [国务院关于构建更加完善的要素市场化配置和机制的意见 - 202004](http://www.scopsr.gov.cn/xwzx/szyw/202004/t20200410_374261.html) 数据作为继土地、劳动力、资本和技术之后的第五生产要素
    * [国务院-“十四五”数字经济发展规划 -202112](http://www.gov.cn/zhengce/content/2022-01/12/content_5667817.htm) 数据要素是数字经济深化发展的核心引擎
    * [国务院关于加快建设全国统一大市场的意见 -202204](http://www.gov.cn/zhengce/2022-04/10/content_5684385.htm) 战略高度加快建设全国统一大市场
* **各省政策**
    [《参考各省政策和数字交易市场补充》](./digitalEconomy.md)


#### 重要认证指南
* [TRUSTe](https://trustarc.com/) - 美国隐私认证权威机构TrustArc关于隐私合规和数据治理方面比较权威的认证
* [ePrivacyseal](https://www.eprivacy.eu/en/home/) - 欧洲隐私认证权威机构ePrivacy颁发的隐私合规方向的认证
* [PCI-DSS](https://www.pcisecuritystandards.org/pdfs/chinese_simplified_pci_dss_audit_procedures_v1-1.pdf)- 支付卡服务的全球认证
* [ISO/IEC 27001:2022](https://www.iso.org/standard/27001) - 信息安全管理体系（ISMS，取代 2013 版）
* [ISO/IEC 27701:2025](https://www.iso.org/standard/85819.html) - 隐私信息管理体系（PIMS，2025-10 发布独立版，取代 2019 扩展版）
* [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) - 人工智能管理体系（AIMS）
* [ISO/IEC 27018:2025](https://www.iso.org/standard/27018) - 公有云 PII 处理者保护实践指南（2025 第三版）
* [SOC 1](https://us.aicpa.org/interestareas/frc/assuranceadvisoryservices/aicpasoc1report) 概述于认证协议标准声明(SSAE) 18，SOC 1关注的是服务组织的内部控制
* [SOC 2](https://us.aicpa.org/interestareas/frc/assuranceadvisoryservices/aicpasoc2report) SOC 2是一个受限使用报告，关注的是与AICPA的信任服务标准(TSCs)概述的`合规和运营`相关 | [soc 2工具](https://github.com/strongdm/comply)
* [SOC 3](https://us.aicpa.org/interestareas/frc/assuranceadvisoryservices/aicpasoc3report) SOC 3是一个通用使用报告，由服务组织自由分发，是个较好的营销工具。
* [信通院认证](http://www.chinattl.com/) - 国内置信度比较高的认证，覆盖面和子类非常广，主要落地是泰尔实验室

## 隐私组织

* 监管机构查询：[List of DPAs](https://pdpecho.com/the-list/)
* 全球重要监管机构
    * [EDPB- European Data Protection Board](https://edpb.europa.eu/edpb_en)
    * [EDPS- European Data Protection Supervisor](https://edps.europa.eu/_en)
    * [DPC- Data Protection Commission](https://dataprotection.ie/)
    * [ENISA - European Union Agency for Cybersecurity](https://www.enisa.europa.eu/)
    * [CNIL - 法国： Commission Nationale de l'Informatique et des Libertés ](https://www.cnil.fr/en/home)
    * [ICO - UK Information Commissioner's Office ](https://ico.org.uk/)
    * [OAIC - Office of the Australian Information Commissioner ](https://www.oaic.gov.au/)
    * [PPC - 日本： Personal Information Protection Commission ](https://www.ppc.go.jp)
    * [OPC - 加拿大：Office of the Privacy Commissioner of Canada  ](https://www.priv.gc.ca/en/)
    * [AEPD - 西班牙：Agencia Española de Protección de Datos](https://www.aepd.es/es)
    * [HDPA - 希腊： Hellenic Data Protection Authority](http://www.dpa.gr/en/hdpa/profile)

* 其他重要机构
    * [IAPP - International Association of Privacy Professionals](https://iapp.org/) - 国际隐私专业人员协会
    * [EUROPRIVACY CERTIFICATION](https://www.europrivacy.org/) - GDPR唯一官方认证机构
    * [W3C Privacy Interest Group](https://www.w3.org/Privacy/) - 主要针对web隐私
    * [CUPS - CyLab Usable Privacy and Security Laboratory](https://cups.cs.cmu.edu/) - 隐私和安全一些可用性的前沿研究
    * [EPIC - Electronic Privacy Information Center](https://epic.org/) - 美国提倡隐私保护组织
    * [FPF - Future of Privacy Forum](https://fpf.org/) - 未来隐私技术交流研究
    * [UN/WP.29：The UNECE World Forum for Harmonization of Vehicle Regulations](https://unece.org/wp29-introduction) 联合国世界车辆法规协调论坛

## 相关白皮书

* 国内白皮书（评分纯属个人意见，5分推荐，4分值得一读，3分有时间就看看，2分不值得，1分垃圾）
    * [2022-开放群岛社区-《跨境数据流通合规和技术应用白皮书》](./files/whitepaper/2022-开放群岛开源社区-跨境数据流通合规与技术应用白皮书.pdf)
        * **3分** | 针对跨境法规、数据安全网关、跨境整体技术有个概括性的介绍。
    * [2022-信通院-《数据要素白皮书》](./files/whitepaper/2022-信通院%20-%20数据要素白皮书.pdf)
        * **3分** | 针对数据要素做了比较全面的陈述，尤其是数据的三次价值。
    * [2022-华为-《隐私保护治理白皮书》](./files/whitepaper/2022-华为-隐私保护治理白皮书.pdf)
        * **3分** | 没有特别多新东西，还是比较体系化的介绍，[参考分析](https://github.com/international-explore/awesome-privacy-chinese/blob/main/news/202211.md#%E5%8D%8E%E4%B8%BA%E9%A6%96%E6%AC%A1%E5%8F%91%E5%B8%83%E9%9A%90%E7%A7%81%E4%BF%9D%E6%8A%A4%E6%B2%BB%E7%90%86%E7%99%BD%E7%9A%AE%E4%B9%A6)
    * [2022-阿里云安全-《2022云上政府数据安全指南》](./files/whitepaper/2022-阿里云-云上政府数据安全指南.pdf)
        * **5分** | 对于安全的整体框架，落地路径，关键技术和场景都给出了非常清晰的建议
    * [2022-北京政府-自动驾驶数据分类分级白皮书](./files/whitepaper/2022-北京市-北京市高级别自动驾驶示范区数据分类分级方法白皮书.pdf)
        * **4分** | 给出了明确的数据分级和保护分级
    * [2022-蚂蚁集团-《可信密态计算白皮书》](./files/whitepaper/2022-蚂蚁-可信密态计算白皮书.pdf)
        * **3分** | 数据密态计算（TECC）整体做了个入门介绍
    * [2022-网信办-《2021数字中国发展报告》](./files/whitepaper/2022-数字中国发展报告-网信办.pdf)
        * **4分** | 权威报告，涵盖大量权威、准确数据，[参考分析](./news/202208.md)
    * [2022-国浩律师-《国外数据安全政策研究报告》](./files/whitepaper/2022-律所-国外数据安全政策研究报告.pdf)
        * **3分** | 各国的政策给出比较浅显的一些分析
    * [2022-信通院-《OTT终端数据安全和个人信息保护》](./files/whitepaper/2022-信通院-OTT终端数据安全和个人信息保护研究报告（2022年）.pdf)
        * **3分** | 聚焦在终端安全（劫持、欺诈等）和个人信息保护（过采、泄露、偷采等）
    * [2022-腾讯-《监管科技白皮书》](./files/whitepaper/2022-腾讯-科技向善%20数实共创%20监管科技白皮书.pdf)
        * **3分** | 介绍了全球监管科技（RegTech）和核心问题，策略以及目前解法，重点还是数据处理和共享
    * [2022-工信部-《数据传输安全白皮书》](./files/whitepaper/2022-工业部-《数据传输白皮书》.pdf)
        * **3分** | 权威报告，可落地的内容不太多，第四章聚焦合规
    * [2022-财经&社科院-《个性化广告合规发展研究报告》](./files/whitepaper/2022-财经-个性化广告合规发展研究报告.pdf)
        * **3分** | 产品三个关键点：告知和用户同意,opt-out,避免直接定位人；使用还是隐私计算
    * [2022-信通院-《中国数字经济发展报告》](./files/whitepaper/2022-信通院-中国数字经济发展报告.pdf)
        * **3分** | 提出了四化框架和强治理、强要素、强市场的三大关键措施
    * [2022-隐私计算联盟-《可信隐私计算研究报告》](./files/whitepaper/2022-可信隐私计算研究报告-隐私计算中心.pdf)
        * **3分** | 提出了隐私计算的整体框架和测试框架，重在评测，[参考分析](./news/202207.md)
    * [2022-德勤-《2022技术趋势（中文版）》](./files/whitepaper/2022技术趋势（中文版）-德勤-2022.pdf)
        * **3分** | 第一章重点介绍了了数据跨界和共享，三个关键词：机遇、易用性和隐私，落脚点还是隐私计算
    * [2022-ECC-《边缘学习：隐私计算白皮书》](./files/whitepaper/2022-ECC-边缘学习：隐私计算白皮书.pdf)
        * **4分** | 对边缘计算、隐私计算的基础概念介绍比较清晰，可以做为比较好的入门
    * [2022-腾讯-《数据安全产业大数据白皮书》](./files/whitepaper/2022-腾讯-数字安全产业大数据白皮书.pdf)
        * **3分** | 涉猎阅读型，简介了全球安全产业的发展和现状，以及主要上市公司
    * [2022-工业协会-《广东省新型数据中心发展白皮书》](./files/whitepaper/2022-工业协会-广东省新型数据中心发展白皮书.pdf)
        * **3分** | 数据中心核心点集约、高效、绿色、安全，重点第六章介绍趋势中提到安全可信和隐私性。
    * [2021-腾讯-《腾讯隐私计算白皮书2021》](./files/whitepaper/2021-腾讯隐私计算白皮书2021.pdf)
        * **4分** | 介绍隐私计算的概念、现状以及主要算法，可以作为不错的入门学习
    * [2021-德勤-《移动应用个人信息保护白皮书》](./files/whitepaper/2021-10德勤移动应用个人信息保护白皮书.pdf)
        * **3分** | 结合oppo现状介绍移动端信息保护的整体框架，可以作为体系化设计的参考
    * [2021-信通院-《隐私保护计算技术研究报告》](./files/whitepaper/2020-信通院-隐私保护计算技术研究报告.pdf)
        * **3分** | 隐私计算概念、关键技术和应用案例
    * [2021-安永-《全球数据合规与隐私科技发展报告》](./files/whitepaper/2021-安永-全球数据合规与隐私科技发展报告.pdf)
        * **4分** | 挑战、监管现状、发展趋势等介绍的比较多，真正贴近的治理的干货较少
    * [2021-阿里云-《数据安全隐私保护》白皮书](./files/whitepaper/2021-阿里云-数据安全隐私保护白皮书.pdf)
        * **3分** | 阿里云功能介绍，涵盖基础设施风险、云上数据保护工具、数据管理工具等
    * [2021-工行-《隐私计算推动金融业数据生态建设》白皮书](./files/whitepaper/2021-11《隐私计算推动金融业数据生态建设》白皮书.pdf)
        * **3分** | 工行和华控清交在金融数据流通方向的一些思考
    * [2021-微众&毕马威-《隐私计算行业研究报告》白皮书](./files/whitepaper/2021-微众&毕马威-隐私计算行业研究报告.pdf)
        * **3分** | 隐私计算的一些数据和建议，整体看觉的目前尚未形成标准
    * [2021-CB INSIGHT-《中国隐私计算技术与市场发展研究报告》](./files/whitepaper/2021-12中国隐私计算技术与市场发展研究报告.pdf)
        * **3分** | 市场、技术路线和形式的一些分析，技术赋能市场要素流通将迎来风口
    * [2021-移动-《隐私计算白皮书》](./files/whitepaper/2021-移动-隐私计算白皮书.pdf)
        * **3分** | 涉及一些通信行业和海外，关注该行业的可以看下
    * [2021-隐私计算联盟-《隐私计算法律与合规研究白皮书》](./files/whitepaper/2021-隐私计算联盟-隐私计算法律与合规研究白皮书.pdf)
        * **3分** | 对法规和合规要点牵涉的多一些。
    * [2021-甲子光年-《隐私计算行业研究报告》](./files/whitepaper/2021-甲子光年-隐私计算行业研究报告.pdf)
        * **3分** | 数据孤岛问题和数据互通价值浅析
    * [2021-交通银行-《隐私计算金融应用蓝皮书》](./files/whitepaper/2021-交通银行-隐私计算金融应用蓝皮书.pdf)
        * **3分** | 金融行业和交行的实际应用case还是比较多的
    * [2021-信通院-《中国算力发展指数白皮书》](./files/whitepaper/2021-信通院-中国算力发展指数白皮书.pdf)
        * **3分** | 结合“东数西算”，可以简单看下算力分布
    * [2021-信通院-《数据安全风险分析及应对策略研究》](./files/whitepaper/2021-信通院-数据安全风险分析及应对策略研究.pdf)
        * **3分** | 重点在过度采集、弱口令、权限分配、api攻击等方面。

* 海外白皮书
    * [2022-OECD-《cross-border data flows》](./files/whitepaper/2022-OECD-crossborder_data_flows.pdf)
        * **3分** | 针对数据跨境在7国和20国集团的进程、政策和审议
    * [2022-联合国-《隐私权-递隐私权特别报告》](https://documents-dds-ny.un.org/doc/UNDOC/GEN/N22/594/47/PDF/N2259447.pdf?OpenElement)
        * **3分** | 提出了隐私权的十大原则。[细节参考](./principles.md)
    * [2022-cisco-《consumer privacy survey 2022》](./files/whitepaper/2022-cisco%20consumer-privacy-survey-2022.pdf)
        * **4分** | 用户关心的问题和建议都还不错，[参考分析](./news/202210.md)
    * [2022-OAIC-《OAIC annual report 2022》](./files/whitepaper/2022_OAIC_annual-report_final.pdf)
        * **2分** | 澳大利亚监管机构年度报告，聚焦在生物指纹数据和面部识别技术
    * [2022-TrustArc-《Global Privacy Benchmarks Report》](./files/whitepaper/2022-TrustArc-global_privacy_benchmarks_report.pdf)
        * **3分** | 全球隐私趋势、挑战和提升隐私的关键因素[参考分析](./news/202209.md)
    * [2022-思科-《privacy becomes mission critical》](./files/whitepaper/2022-思科-2021年数据隐私基准研究报告.pdf)
        * **4分** | 隐私和相关问题的分析，[参考分析](./news/202208.md)
    * [2021-Uber-《ESG report》](./files/whitepaper/2021-Uber-ESG-Report.pdf)
        * **3分** | uber esg的进展和报告，涉及整体隐私的设计和理念
    * [2021-aws-《risk and compliance white_paper》](./files/whitepaper/2021_AWS_Risk_and_Compliance_Whitepaper.pdf)
        * **3分** | aws合规的一些简介，偏产品和功能介绍，干货较少，下同
    * [2020-aws-《aws security white_paper》](./files/whitepaper/2020-AWS_Security_Whitepaper.pdf)
    * [2019-apple-《safari privacy white paper》](./files/whitepaper/2019-apple-Safari_White_Paper_Nov_2019.pdf)
        * **3分** | 苹果safari隐私白皮书，重点介绍了浏览器的一些隐私功能

## 隐私创业企业

* 海外创业公司
    * [trustArc - 隐私管理](https://trustarc.com/) | 理念：Streamline Privacy Management & Reduce costs.
    * [onetrust - 隐私管理](https://www.onetrust.com/) | 理念：Make Trust Your Competitive Advantage
    * [Drata - 自动化隐私风险管理](https://drata.com/) 理念：Trust, Automated.
    * [disconnect - 网络追踪和安全](https://disconnect.me/) | 理念：Powerful privacy protection with one tap
    * [incountry - 数据本地化](https://incountry.com/) | 理念：GLOBAL APPS, LOCAL COMPLIANCE
    * [cookiepro - cookie解决方案](https://www.cookiepro.com/) | 理念：get cookie compliance
    * [flow security - 数据安全平台](https://www.flowsecurity.com/) |理念：Securing Data Wherever it Flows
    * [adzapier - CMP同意管理](https://adzapier.com/) |理念：have access to meaningful data
    * [cloaked - 号码和邮箱保护](https://www.cloaked.app/) |理念：Never feel forced to share your personal phone number or email.
    * [pixalate - 儿童隐私保护](https://www.pixalate.com/) |理念：fraud protection, privacy, and compliance analytics platform
    * [safebase - 安全管理中心](https://safebase.io/) |理念：Showcase your security program and streamline workflows.
    * [shardsecure - 数据合规安全](https://shardsecure.com/overview) |理念：Data resilience, security, and privacy for hybrid- and multi-cloud environments.
    * [getvisibility - 数据标注分级和保护](https://www.getvisibility.com/) | 理念：发现、分级、保护
    * [duckduckgo.com - 隐私搜索引擎](https://duckduckgo.com/) | 理念：我们从不存储你的个人信息
    * [consentmanager - CMP](https://www.consentmanager.net/) | 重心： Higher Acceptance-Rates & Lower Bounce-Rate
    * [privado - 数据识别和保护](https://www.privado.ai/about) | 重心： The Developer Friendly Privacy Platform
    * [clarip - 隐私管理平台](https://www.clarip.com) | 重心： DATA RISK INTELLIGENCE
    * [clear - GDPR solution](https://www.cleargdpr.com/) | 特点： with Blockchain anchored chain-of-custody records [git工具](https://github.com/ClearGDPR/ClearGDPR)

* 国内创业公司
    * [数牍科技 - 隐私计算](https://www.sudoprivacy.com/) | 理念：安全高性能的隐私计算平台
    * [红途科技 - 数据隐私治理](http://www.htcctech.com/) | 理念：打造全链路数据隐私合规管理平台
    * [亿信华辰 - 数据治理](https://www.esensoft.com/) | 理念：双引擎驱动，打通数据全生命周期
    * [洞见科技 - 隐私计算](https://www.insightone.cn/) | 理念：让数据价值安全释放 - 网信国家队"中电科"投资。
    * [安恒信息 - 数字安全](https://www.dbappsecurity.com.cn/) | 理念：数字经济的安全基石 - 几个数据安全产品理念不错
    * [星云 Clustar - 隐私计算与算力融合](https://www.clustar.ai/) | 理念：数融有道 数智无界
    * [富数科技 - 安全计算](https://www.fudata.cn/) | 理念：构建数据安全桥梁、保护隐私，释放价值
    * [翼方健数 - 安全计算](https://www.basebit.ai/) | 理念：隐私安全计算加速数据要素流动，激活数据共享价值
    * [华控清交 - 安全计算](https://www.tsingj.com/) | 理念：让数据安全融合，使信任变得简单
    * [原语科技 - 隐私计算](https://www.primihub.com/) | 目前平台已经在GitHub开源：[PrimiHub](https://github.com/primihub/primihub)
    * [锘崴科技 - 隐私计算](https://nvxclouds.com/) | 理念：链接数据价值 做隐私安全的守护者

## 大厂隐私中心

* 海外大厂隐私
    * [apple隐私中心](https://www.apple.com.cn/privacy/) | 隐私是每个人的基本权利，同时也是 Apple 的一项核心价值观。
    * [google隐私中心](https://policies.google.com/?hl=zh-CN) | We keep more people safe online than anyone else in the world |[隐私原则](https://safety.google/principles/?hl=zh_CN)。
    * [uber新隐私中心](https://privacy.uber.com/privacy/center) | Your trust is important to us | [隐私原则](https://www.uber.com/global/en/privacy/overview)
    * [facebook新隐私中心](https://www.facebook.com/privacy/center)
    * [aws隐私中心](https://aws.amazon.com/cn/compliance/data-privacy/) | 通过透明度赢取信任
    * [tiktok隐私中心](https://www.tiktok.com/safety/en/) |创造一个让每个人都感到安全和舒适的温馨环境
    * [twitter隐私中心](https://privacy.twitter.com/en) |Control your Twitter experience

* 国内大厂隐私
    * [腾讯隐私中心](https://privacy.qq.com/home) |腾讯视用户信息安全与隐私保护为自己的生命线
    * [华为隐私中心](https://consumer.huawei.com/cn/privacy/) |华为用创新科技保护你的隐私
    * [小米隐私中心](https://privacy.miui.com/) |小米一直将用户的信息安全和隐私保护视为我们的生存之本。
    * [阿里隐私中心](https://privacy.alibabagroup.com/#/home) |安全有责 隐私有界
    * [阿里云隐私中心](https://security.aliyun.com/trust) |云即信任
    * [百度隐私中心](http://privacy.baidu.com/)  | 同意，透明，可控
    * [印象笔记隐私中心](https://www.yinxiang.com/privacy/) | 数据是用户的，受保护，可转移
* 国内大厂安全中心
    * [华为云数据安全中心](https://support.huaweicloud.com/dsc/index.html)
    * [腾讯云数据安全中心](https://cloud.tencent.com/product/dsgc)
    * [阿里云数据安全中心](https://help.aliyun.com/product/88674.html)
    * [百度数据安全中心](https://anquan.baidu.com/product/dpsec)
    * [360数据安全中心](https://360.net/product-center/360-data-safe/data-encrypt-system)
    * [小米安全中心](https://trust.mi.com/zh-CN/misrc)
    * [头条安全中心](https://security.bytedance.com/)
    * [美团安全中心](https://security.meituan.com/)

<!-- OSS_LIBS_START -->
## 2026 开源隐私与数据安全工具库（105 个实测活跃）

> 全部 **105** 个开源仓库均于 `2026-12-29` 经 GitHub API 实测核验（**零归档、零僵尸仓**，剔除 `protectai/llm-guard`、`ethyca/fides`、`bytedance/godlp` 等已归档/停更项目；机读清单见 [`compliance/data/oss_libraries.json`](./compliance/data/oss_libraries.json)，支持每日雷达自动发现增量新库）。

### 1. PII 识别、脱敏、合成数据与保险库

| 仓库 | 语言 | 许可 | Stars | 最近更新 | 工程定位 |
|---|---|---|---:|---|---|
| [google/magika](https://github.com/google/magika) | Rust | Apache-2.0 | 19,113 | 2026-12-15 | Google 开源 AI 文件类型识别引擎（Rust），毫秒级识别百余类格式，防伪装后缀绕过 DLP。 |
| [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) | Python | MIT | 12,831 | 2026-12-27 | 旗舰开源 PII 识别与脱敏框架（原 microsoft/presidio），覆盖文本、图像与结构化数据。 |
| [maziyarpanahi/openmed](https://github.com/maziyarpanahi/openmed) | Python | Apache-2.0 | 6,319 | 2026-12-25 | 本地优先医疗与多语种 PII 去标识化 SDK，内置 35 种语言模型与 HIPAA 脱敏能力。 |
| [urchade/GLiNER](https://github.com/urchade/GLiNER) | Python | Apache-2.0 | 4,406 | 2026-12-24 | 轻量级零样本命名实体识别模型，无需大模型成本即可按需提取自定义 PII/敏感实体。 |
| [sdv-dev/SDV](https://github.com/sdv-dev/SDV) | Python | BSL-1.1 (API: NOASSERTION) | 3,622 | 2026-12-24 | 标杆级合成数据框架（SDV），支持单表、多表关联与时序数据隐私合成及保真度评估。 |
| [synthetichealth/synthea](https://github.com/synthetichealth/synthea) | Java | Apache-2.0 | 3,540 | 2026-12-18 | 开源医疗合成患者与 FHIR 电子病历生成器（Java/Apache-2.0），在医疗研发测试中彻底替代真实 PHI。 |
| [GreenmaskIO/greenmask](https://github.com/GreenmaskIO/greenmask) | Go | Apache-2.0 | 1,831 | 2026-12-23 | Go 编写的高性能 PostgreSQL 匿名化与脱敏备份工具，支持确定性变换与子集采样。 |
| [Data-Centric-AI-Community/fg-data-synthetic](https://github.com/Data-Centric-AI-Community/fg-data-synthetic) | Jupyter Notebook | MIT | 1,661 | 2026-09-03 | 开源表格与时序合成数据生成库（原 ydataai/ydata-synthetic），降低真实样本暴露风险。 |
| [securitybunker/databunker](https://github.com/securitybunker/databunker) | Go | MIT | 1,503 | 2026-12-24 | 开源客户敏感数据保险库，隔离加密并令牌化 PII/PHI/KYC 记录以支撑遗忘权与审计。 |
| [mostly-ai/mostlyai](https://github.com/mostly-ai/mostlyai) | Python | Apache-2.0 | 808 | 2026-12-03 | MOSTLY AI 开源合成数据 SDK（Apache-2.0），支持本地合成、差分隐私训练与重识别风险度量。 |
| [arx-deidentifier/arx](https://github.com/arx-deidentifier/arx) | Java | Apache-2.0 | 742 | 2026-12-25 | 经典开源结构化数据匿名化工具库（Java/Apache-2.0），完整支持 k-匿名、l-多样性、t-相近性与重识别风险评估。 |
| [datanymizer/datanymizer](https://github.com/datanymizer/datanymizer) | Rust | MIT | 571 | 2026-03-11 | Rust 编写的高性能数据库脱敏工具（MIT），支持 PostgreSQL/MySQL 流式匿名化与可复现脱敏规则。 |
| [DataFog/datafog-python](https://github.com/DataFog/datafog-python) | Python | MIT | 84 | 2026-11-16 | 零联网本地 AI Agent PII 防火墙（MIT），支持 Claude Code Hook 与 LiteLLM 护栏集成。 |

### 2. 隐私即代码（Privacy-as-Code）、GRC 与同意管理

| 仓库 | 语言 | 许可 | Stars | 最近更新 | 工程定位 |
|---|---|---|---:|---|---|
| [apache/casbin](https://github.com/apache/casbin) | Go | Apache-2.0 | 20,570 | 2026-12-15 | Apache 顶级多语言访问控制框架（Go/Apache-2.0），统一支持 ACL/RBAC/ABAC/ReBAC 权限与合规边界执行。 |
| [prowler-cloud/prowler](https://github.com/prowler-cloud/prowler) | Python | Apache-2.0 | 15,522 | 2026-12-27 | 主流开源云安全与合规巡检平台，覆盖多云与 K8s 的 GDPR、HIPAA、ISO 27001、SOC 2 自动检查。 |
| [open-policy-agent/opa](https://github.com/open-policy-agent/opa) | Go | Apache-2.0 | 12,647 | 2026-12-24 | CNCF 毕业级通用策略即代码引擎（Rego），跨微服务与数据平面统一执行隐私访问与驻留策略。 |
| [kubescape/kubescape](https://github.com/kubescape/kubescape) | Go | Apache-2.0 | 12,086 | 2026-12-27 | CNCF 开源 K8s 合规与安全基线平台（Go/Apache-2.0），支持集群合规评估、运行时监控与镜像 SBOM 分析。 |
| [bridgecrewio/checkov](https://github.com/bridgecrewio/checkov) | Python | Apache-2.0 | 9,254 | 2026-12-27 | 主流基础设施即代码（IaC）合规静态扫描器（Python/Apache-2.0），在部署前拦截违反加密与访问基线的云配置。 |
| [kyverno/kyverno](https://github.com/kyverno/kyverno) | Go | Apache-2.0 | 8,475 | 2026-12-26 | Kubernetes 原生策略即代码引擎，用 YAML 强制执行集群合规准入、数据驻留标签与安全基线。 |
| [cloud-custodian/cloud-custodian](https://github.com/cloud-custodian/cloud-custodian) | Python | Apache-2.0 | 6,132 | 2026-12-22 | CNCF 开源云治理与合规即代码引擎（Python/Apache-2.0），跨多云实时强制执行加密、留存与数据驻留策略。 |
| [orestbida/cookieconsent](https://github.com/orestbida/cookieconsent) | JavaScript | MIT | 5,829 | 2026-12-05 | 轻量零依赖原生 JS Cookie 同意管理插件（MIT），支持 GDPR/ePrivacy 分级授权与脚本阻断。 |
| [intuitem/ciso-assistant-community](https://github.com/intuitem/ciso-assistant-community) | Python | AGPL-3.0 + EE Commercial (API: NOASSERTION) | 4,823 | 2026-12-27 | 一站式开源 GRC 合规治理平台，内置 200+ 全球法规框架映射（含 GDPR、EU AI Act、ISO 27001）。 |
| [cavi-au/Consent-O-Matic](https://github.com/cavi-au/Consent-O-Matic) | JavaScript | MIT (API: NOASSERTION) | 4,383 | 2026-02-07 | 奥胡斯大学开源同意弹窗自动应答与暗黑模式审计工具（JS/MIT），支持 IAB TCF 与主流 CMP 规则检测。 |
| [osano/cookieconsent](https://github.com/osano/cookieconsent) | JavaScript | MIT | 3,590 | 2026-12-02 | 广泛部署的开源前端 Cookie 同意横幅组件（JS/MIT），适配 EU GDPR、ePrivacy 与加州 CCPA 告知要求。 |
| [ComplianceAsCode/content](https://github.com/ComplianceAsCode/content) | Shell | BSD-3-Clause (API: NOASSERTION) | 2,886 | 2026-12-26 | 机器可读系统合规基线库（SCAP/Ansible/Bash），覆盖 CIS、HIPAA、PCI-DSS 与 NIST 800-53。 |
| [c15t/c15t](https://github.com/c15t/c15t) | TypeScript | Apache-2.0 | 2,086 | 2026-12-23 | 新一代开发者友好开源同意管理框架（TS/Apache-2.0），适配 React/Next.js/Vue 与 IAB TCF。 |
| [cedar-policy/cedar](https://github.com/cedar-policy/cedar) | Rust | Apache-2.0 | 1,992 | 2026-12-23 | AWS 开源可形式化验证的策略语言引擎（Rust/Apache-2.0），用于声明式编写与数学校验细粒度隐私与访问控制策略。 |
| [kiprotect/klaro](https://github.com/kiprotect/klaro) | JavaScript | BSD-3-Clause (API: NOASSERTION) | 1,537 | 2025-03-27 | 开源隐私友好型网站同意管理平台（原 klaro-org/klaro，BSD-3-Clause），轻量可控自托管。 |
| [AmauriC/tarteaucitron.js](https://github.com/AmauriC/tarteaucitron.js) | JavaScript | MIT | 1,065 | 2026-12-26 | 契合法国 CNIL 口径的开源 GDPR Cookie 与追踪器同意管理脚本（JS/MIT），在明确授权前阻断第三方脚本。 |
| [Privado-Inc/privado](https://github.com/Privado-Inc/privado) | Python | LGPL-3.0 | 670 | 2026-12-22 | 开源隐私静态代码扫描器（LGPL-3.0），自动追踪源码中 PII 采集存储与第三方流出路径。 |

### 3. 隐私增强计算（PETs：联邦学习 / MPC / 同态加密 / 差分隐私 / TEE）

| 仓库 | 语言 | 许可 | Stars | 最近更新 | 工程定位 |
|---|---|---|---:|---|---|
| [OpenMined/PySyft](https://github.com/OpenMined/PySyft) | Python | Apache-2.0 | 10,073 | 2026-12-23 | OpenMined 旗舰隐私增强计算平台，支持不迁移、不直视原始敏感数据开展远程分析与建模。 |
| [flwrlabs/flower](https://github.com/flwrlabs/flower) | Python | Apache-2.0 | 7,255 | 2026-12-27 | 全球活跃度最高的开源联邦学习与联邦 AI 框架（原 adap/flower），跨框架支持大规模隐私协同训练。 |
| [FederatedAI/FATE](https://github.com/FederatedAI/FATE) | Python | Apache-2.0 | 6,115 | 2026-11-26 | Linux Foundation 托管工业级联邦学习框架（微众发起），金融与政务合规场景落地深厚。 |
| [microsoft/SEAL](https://github.com/microsoft/SEAL) | C++ | MIT | 4,077 | 2026-12-27 | 微软开源高性能 C++ 同态加密库（MIT），完整实现 BFV、BGV 与 CKKS 方案。 |
| [google/differential-privacy](https://github.com/google/differential-privacy) | Go | Apache-2.0 | 3,385 | 2026-12-23 | Google 开源生产级差分隐私工具集（Go/C++/Java），含差分隐私统计聚合与 DP SQL。 |
| [secretflow/secretflow](https://github.com/secretflow/secretflow) | Python | Apache-2.0 | 2,721 | 2026-12-11 | 蚂蚁集团开源统一隐私计算框架「隐语」，原生融合 MPC、联邦学习、同态加密与 TEE。 |
| [meta-pytorch/opacus](https://github.com/meta-pytorch/opacus) | Python | Apache-2.0 | 1,977 | 2026-09-24 | Meta/PyTorch 开源深度学习差分隐私训练库（原 pytorch/opacus），支持高效 DP-SGD 与预算追踪。 |
| [zama-ai/tfhe-rs](https://github.com/zama-ai/tfhe-rs) | Rust | BSD-3-Clause-Clear (API: NOASSERTION) | 1,695 | 2026-12-27 | Zama 开源纯 Rust TFHE 全同态加密库，支持密文态布尔/整数运算与硬件加速。 |
| [tuneinsight/lattigo](https://github.com/tuneinsight/lattigo) | Go | Apache-2.0 | 1,463 | 2026-12-23 | Go 语言实现的生产级格密码多方同态加密库（Apache-2.0），支持 BFV/BGV/CKKS 与门限分布式同态计算。 |
| [zama-ai/concrete-ml](https://github.com/zama-ai/concrete-ml) | Python | BSD-3-Clause-Clear (API: NOASSERTION) | 1,459 | 2026-11-04 | 基于全同态加密的隐私机器学习框架，将 scikit-learn/PyTorch 模型自动编译为密文推理电路。 |
| [primihub/primihub](https://github.com/primihub/primihub) | C++ | Apache-2.0 | 1,413 | 2025-10-22 | 原语科技开源隐私计算平台 PrimiHub（C++/Apache-2.0），支持隐私求交（PSI）、匿踪查询（PIR）、MPC 与联邦学习。 |
| [openfheorg/openfhe-development](https://github.com/openfheorg/openfhe-development) | C++ | BSD-2-Clause | 1,246 | 2026-12-26 | 社区联合维护的标准开源 C++ 全同态加密库（BSD-2-Clause），覆盖主流 FHE 与门限多方同态加密。 |
| [data61/MP-SPDZ](https://github.com/data61/MP-SPDZ) | C++ | BSD-3-Clause (API: NOASSERTION) | 1,206 | 2026-12-23 | CSIRO Data61 开源旗舰多方安全计算框架（C++/BSD-3-Clause），内置 40+ 主流 MPC 协议与 Python 级 DSL。 |
| [OpenMined/TenSEAL](https://github.com/OpenMined/TenSEAL) | C++ | Apache-2.0 | 1,049 | 2026-10-23 | OpenMined 开源张量同态加密计算库（C++/Python，基于 Microsoft SEAL），支持 CKKS/BFV 密文张量运算与隐私机器学习推理。 |
| [NVIDIA/NVFlare](https://github.com/NVIDIA/NVFlare) | Python | Apache-2.0 | 1,034 | 2026-12-27 | NVIDIA 开源企业级联邦学习运行环境（Python/Apache-2.0），原生结合差分隐私与同态加密支撑医疗/金融多方协同训练。 |
| [google/heir](https://github.com/google/heir) | MLIR | Apache-2.0 | 965 | 2026-12-28 | Google 开源基于 MLIR 的全同态加密编译器（Apache-2.0），自动将高级程序与计算图编译优化为 FHE 密文电路。 |
| [IBM/differential-privacy-library](https://github.com/IBM/differential-privacy-library) | Python | MIT | 922 | 2026-12-21 | IBM 开源差分隐私机器学习库 Diffprivlib（Python/MIT），提供与 scikit-learn 兼容的差分隐私分类/聚类与统计工具。 |
| [google/private-join-and-compute](https://github.com/google/private-join-and-compute) | C++ | Apache-2.0 | 864 | 2026-12-25 | Google 开源隐私求交聚合协议库（C++/Apache-2.0），在不暴露双方原始用户 ID 前提下完成跨组织联合统计。 |
| [gramineproject/gramine](https://github.com/gramineproject/gramine) | C | LGPL-3.0 | 777 | 2026-12-27 | Linux Foundation 机密计算库操作系统（C/LGPL-3.0），支持未修改 Linux 应用直接运行于 Intel SGX/TDX 硬件可信区。 |
| [Dstack-TEE/dstack](https://github.com/Dstack-TEE/dstack) | Rust | Apache-2.0 | 610 | 2026-12-28 | 开源机密 AI 硬件可信执行环境框架（Rust/Apache-2.0），面向 Intel TDX 与机密 GPU 实现可验证隐私 AI 推理。 |
| [OpenMined/PyDP](https://github.com/OpenMined/PyDP) | Python | Apache-2.0 | 550 | 2026-05-11 | OpenMined 维护的 Google 差分隐私库 Python 封装（Apache-2.0），便于数据团队在 Python 中落地可审计差分隐私统计。 |
| [opendp/opendp](https://github.com/opendp/opendp) | Rust | MIT | 458 | 2026-12-27 | 哈佛 OpenDP 计划开源模块化差分隐私库（Rust+Python，MIT），每个算子均附严谨数学证明。 |
| [confidential-containers/confidential-containers](https://github.com/confidential-containers/confidential-containers) | D2 | Apache-2.0 | 428 | 2026-11-25 | CNCF 机密计算容器项目，将 Intel TDX/AMD SEV-SNP 硬件 TEE 隔离原生融入 K8s 容器调度。 |

### 4. AI / LLM / Agent 安全护栏、红队评测与出口 DLP

| 仓库 | 语言 | 许可 | Stars | 最近更新 | 工程定位 |
|---|---|---|---:|---|---|
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | Python | Apache-2.0 | 30,799 | 2026-12-18 | NVIDIA 开源 AI Agent Skill 与 MCP 安全扫描器（Apache-2.0），检测提示词注入与数据外泄。 |
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | TypeScript | MIT | 28,914 | 2026-12-27 | 声明式 AI/LLM 红队评测与安全扫描工具（MIT），内置 PII 泄露、提示词注入与 RAG 越权测试。 |
| [NVIDIA/garak](https://github.com/NVIDIA/garak) | Python | Apache-2.0 | 13,420 | 2026-12-22 | NVIDIA 开源大模型漏洞扫描器（“LLM 界 nmap”），系统探测注入、训练数据提取与越狱风险。 |
| [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard) | Python | Apache-2.0 | 8,095 | 2026-12-11 | 腾讯开源全栈 AI 红队平台（Apache-2.0），覆盖 AI 基础设施、Agent/MCP 扫描与越狱评测。 |
| [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | Python | Apache-2.0 (API: NOASSERTION) | 7,870 | 2026-12-22 | NVIDIA 开源可编程 LLM/Agent 运行时安全护栏（原 NVIDIA/NeMo-Guardrails），支持 PII 拦截与主题约束。 |
| [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) | Python | Apache-2.0 | 7,725 | 2026-12-22 | 可组合 LLM 输入输出安全校验框架（Apache-2.0），通过验证器生态拦截敏感数据外泄与违规输出。 |
| [Trusted-AI/adversarial-robustness-toolbox](https://github.com/Trusted-AI/adversarial-robustness-toolbox) | Python | MIT | 6,368 | 2026-12-28 | LF AI & Data 旗舰对抗机器学习与隐私攻防库（Python/MIT），覆盖投毒、模型窃取与成员推理隐私泄露评估。 |
| [Giskard-AI/giskard-oss](https://github.com/Giskard-AI/giskard-oss) | Python | Apache-2.0 | 6,034 | 2026-12-28 | 开源 LLM 与智能体评测与漏洞扫描库（Python/Apache-2.0），自动检测 PII 泄露、提示词注入、幻觉与算法偏见。 |
| [microsoft/PyRIT](https://github.com/microsoft/PyRIT) | Python | MIT | 5,460 | 2026-12-27 | 微软开源生成式 AI 自动化红队框架（已从 Azure/PyRIT 迁至 microsoft/PyRIT，MIT），支持多轮自适应攻击。 |
| [meta-llama/PurpleLlama](https://github.com/meta-llama/PurpleLlama) | Python | Llama-3.2-Community (API: NOASSERTION) | 4,542 | 2026-12-23 | Meta 开源大模型安全套件，涵盖 CyberSecEval 基准、Llama Guard 分类器与 Prompt Guard 注入检测。 |
| [UKGovernmentBEIS/inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai) | Python | MIT | 3,691 | 2026-12-28 | 英国 AI 安全研究所（AISI）官方开源大模型安全评测框架（Python/MIT），支持智能体风险与合规基准复现。 |
| [snyk/agent-scan](https://github.com/snyk/agent-scan) | Python | Apache-2.0 | 3,403 | 2026-12-24 | AI Agent 与 MCP 安全扫描器（原 invariantlabs-ai/mcp-scan，Python/Apache-2.0），检测工具投毒、提示词注入与凭证窃取。 |
| [confident-ai/deepteam](https://github.com/confident-ai/deepteam) | Python | Apache-2.0 | 3,182 | 2026-12-10 | 开源大模型与 AI Agent 红队评测框架（Python/Apache-2.0），覆盖 40+ 漏洞类型与 PII 泄露、提示词注入及 OWASP 合规测试。 |
| [cisco-ai-defense/skill-scanner](https://github.com/cisco-ai-defense/skill-scanner) | Python | Apache-2.0 (API: NOASSERTION) | 2,932 | 2026-12-23 | 思科 AI Defense 开源 Agent Skill 安全扫描器（Python/Apache-2.0），识别隐蔽指令注入与数据外泄风险。 |
| [fairlearn/fairlearn](https://github.com/fairlearn/fairlearn) | Python | MIT | 2,322 | 2026-12-26 | 开源算法公平性与偏见审计工具包（Python/MIT），支持自动化决策模型的群体公平度量化与偏差缓解。 |
| [pipelab-org/pipelock](https://github.com/pipelab-org/pipelock) | Go | Apache-2.0 | 1,071 | 2026-12-28 | Go 编写的开源 AI Agent 防火墙（Apache-2.0），在 MCP 与网络出口侧实时拦截密钥/PII 外泄与提示词注入，并输出可验证审计回执。 |

### 5. 数据分类分级、元数据血缘与细粒度访问控制

| 仓库 | 语言 | 许可 | Stars | 最近更新 | 工程定位 |
|---|---|---|---:|---|---|
| [open-metadata/OpenMetadata](https://github.com/open-metadata/OpenMetadata) | Java | Apache-2.0 | 16,181 | 2026-12-27 | 一体化开源元数据治理平台（Apache-2.0），内置自动 PII 分类打标、字段血缘与 AI 资产治理。 |
| [datahub-project/datahub](https://github.com/datahub-project/datahub) | Python | Apache-2.0 | 13,152 | 2026-12-27 | 现代数据与 AI 元数据平台（Apache-2.0），支持实时端到端血缘、PII 标签传播与合规管控。 |
| [authzed/spicedb](https://github.com/authzed/spicedb) | Go | Apache-2.0 | 7,307 | 2026-12-23 | 高性能开源 Zanzibar 架构细粒度权限数据库（Go/Apache-2.0），为多租户应用与 RAG 系统提供可审计文档级授权。 |
| [openfga/openfga](https://github.com/openfga/openfga) | Go | Apache-2.0 | 6,336 | 2026-12-27 | CNCF 孵化细粒度关系型权限引擎（Go/Apache-2.0），基于 Zanzibar 模型实现可审计访问控制。 |
| [permitio/opal](https://github.com/permitio/opal) | Python | Apache-2.0 | 5,531 | 2026-12-28 | 开源实时策略分发层 OPAL（Python/Apache-2.0），将权限数据与合规策略变更实时同步至分布式 OPA/Cedar 节点。 |
| [unitycatalog/unitycatalog](https://github.com/unitycatalog/unitycatalog) | Java | Apache-2.0 | 4,472 | 2026-12-28 | LF AI & Data 开源多模态数据与 AI 治理目录（Java/Apache-2.0），统一管控数据表、非结构化文件与 AI 模型权限审计。 |
| [apache/gravitino](https://github.com/apache/gravitino) | Java | Apache-2.0 | 3,526 | 2026-12-26 | Apache 开源跨地域联邦元数据湖，统一管理多云多引擎数据目录、合规标签与数据主权边界。 |
| [OpenLineage/OpenLineage](https://github.com/OpenLineage/OpenLineage) | Java | Apache-2.0 | 2,839 | 2026-12-28 | LF AI & Data 开源数据血缘开放标准与集成套件（Java/Apache-2.0），自动采集 Spark/Airflow/dbt 全链路字段血缘。 |
| [MarquezProject/marquez](https://github.com/MarquezProject/marquez) | Java | Apache-2.0 | 2,329 | 2026-12-20 | OpenLineage 官方参考元数据服务（Apache-2.0），聚合版本化并可视化全链路数据血缘与加工审计。 |
| [apache/polaris](https://github.com/apache/polaris) | Java | Apache-2.0 | 2,158 | 2026-12-27 | Apache 开源 Iceberg 互操作目录，提供细粒度 RBAC 管控与临时凭证签发，杜绝静态密钥滥用。 |
| [apache/ranger](https://github.com/apache/ranger) | Java | Apache-2.0 | 1,097 | 2026-12-26 | 企业级集中式数据授权框架（Apache-2.0），支持敏感标签驱动的列脱敏、行过滤与全链路审计。 |

### 6. 机密扫描、配置加密与防泄漏

| 仓库 | 语言 | 许可 | Stars | 最近更新 | 工程定位 |
|---|---|---|---:|---|---|
| [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | Go | Apache-2.0 | 41,424 | 2026-12-25 | 一站式开源安全扫描器（Go/Apache-2.0），覆盖源码/镜像/云配置密钥泄露检测、合规审计与 SBOM。 |
| [gitleaks/gitleaks](https://github.com/gitleaks/gitleaks) | Go | MIT | 32,176 | 2026-12-09 | 业界标杆开源 Git 密钥泄露扫描工具（Go/MIT），毫秒级拦截源码与提交历史中的 API Key 与私钥。 |
| [trufflesecurity/trufflehog](https://github.com/trufflesecurity/trufflehog) | Go | AGPL-3.0 | 30,375 | 2026-12-24 | 支持实时有效态验证的密钥扫描引擎（Go/AGPL-3.0），覆盖 Git、对象存储、Slack 与镜像。 |
| [getsops/sops](https://github.com/getsops/sops) | Go | MPL-2.0 | 24,166 | 2026-12-27 | CNCF 开源配置文件加密工具 SOPS（Go/MPL-2.0），基于 KMS/age/PGP 仅加密敏感键值，杜绝明文密钥入库。 |
| [semgrep/semgrep](https://github.com/semgrep/semgrep) | C | LGPL-2.1 | 18,537 | 2026-12-25 | 轻量多语言静态分析引擎，广泛用于编写自定义 PII 防打印日志、污点追踪与 CI 防泄露门禁。 |
| [openbao/openbao](https://github.com/openbao/openbao) | Go | MPL-2.0 | 9,856 | 2026-12-24 | Linux Foundation 托管 HashiCorp Vault 社区开源分支（MPL-2.0），提供企业级密钥管理与传输加密。 |
| [Yelp/detect-secrets](https://github.com/Yelp/detect-secrets) | Python | Apache-2.0 | 4,703 | 2026-04-02 | Yelp 开源企业级密钥检测框架（Apache-2.0），通过基线审计在大型存量代码库中精准阻断新增泄露。 |
| [notinferred/keypaste](https://github.com/notinferred/keypaste) | C# | AGPL-3.0 | 2,857 | 2026-12-29 | 基于 KeePass（KDBX）的开源本地密钥管理器（C#/AGPL-3.0），消除明文 .env 文件并对 AI Agent 获取凭据实施人工审批与规则管控。 |
| [GitGuardian/ggshield](https://github.com/GitGuardian/ggshield) | Python | MIT | 2,041 | 2026-12-28 | GitGuardian 开源密钥防泄漏 CLI（Python/MIT），覆盖 500+ 凭证类型，支持 Git 提交、镜像与 IaC 扫描。 |
| [mongodb/kingfisher](https://github.com/mongodb/kingfisher) | Rust | Apache-2.0 | 1,378 | 2026-12-22 | MongoDB 开源高性能 Rust 密钥扫描与实时验证引擎（Apache-2.0），支持爆炸半径映射与多语言嵌入。 |

### 7. 合规 Schema、OSCAL、SBOM 与软件供应链合规

| 仓库 | 语言 | 许可 | Stars | 最近更新 | 工程定位 |
|---|---|---|---:|---|---|
| [anchore/syft](https://github.com/anchore/syft) | Go | Apache-2.0 | 10,135 | 2026-12-28 | 旗舰开源 SBOM 生成引擎 Syft（Go/Apache-2.0），面向容器镜像与代码库自动产出 CycloneDX 与 SPDX 物料清单。 |
| [sigstore/cosign](https://github.com/sigstore/cosign) | Go | Apache-2.0 | 6,572 | 2026-12-21 | Linux Foundation Sigstore 开源制品签名与溯源验证工具（Go/Apache-2.0），为容器镜像、SBOM 与 AI 模型提供可验证签名。 |
| [ossf/scorecard](https://github.com/ossf/scorecard) | Go | Apache-2.0 | 5,970 | 2026-12-25 | OpenSSF 开源软件供应链安全健康度自动评分工具（Go/Apache-2.0），量化评估第三方开源依赖风险。 |
| [DependencyTrack/dependency-track](https://github.com/DependencyTrack/dependency-track) | Java | Apache-2.0 | 4,673 | 2026-12-28 | OWASP 旗舰开源 SBOM 持续监控与软件供应链风险分析平台（Java/Apache-2.0），支持 VEX 与许可证合规治理。 |
| [oss-review-toolkit/ort](https://github.com/oss-review-toolkit/ort) | Kotlin | Apache-2.0 | 2,133 | 2026-12-27 | 企业级开源许可证与软件供应链合规自动化套件 ORT（Kotlin/Apache-2.0），自动生成审计报告与 SBOM。 |
| [guacsec/guac](https://github.com/guacsec/guac) | Go | Apache-2.0 | 1,599 | 2026-12-25 | OpenSSF 开源软件供应链知识图谱 GUAC（Go/Apache-2.0），聚合 SBOM、VEX 与 Scorecard 元数据实现秒级影响面追溯。 |
| [OWASP/www-project-top-10-for-large-language-model-applications](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications) | Python | CC-BY-SA-4.0 (API: NOASSERTION) | 1,566 | 2026-08-05 | OWASP 大模型与生成式 AI 十大安全风险标准，权威定义敏感数据泄露、提示词注入与代理越权分类。 |
| [cdxgen/cdxgen](https://github.com/cdxgen/cdxgen) | JavaScript | Apache-2.0 | 1,168 | 2026-12-28 | 多语言 CycloneDX 全栈物料清单生成器（JS/Apache-2.0），覆盖 SBOM、AI 模型清单（ML-BOM）与密码清单（CBOM）。 |
| [usnistgov/OSCAL](https://github.com/usnistgov/OSCAL) | XSLT | NIST Public Domain (API: NOASSERTION) | 995 | 2026-12-25 | NIST 开放安全控制评估语言（OSCAL），以标准化 JSON/YAML/XML 模型实现合规控制与证据机读化。 |
| [CycloneDX/specification](https://github.com/CycloneDX/specification) | XSLT | Apache-2.0 | 597 | 2026-12-23 | OWASP CycloneDX 全栈物料清单标准（Apache-2.0），涵盖 SBOM、AI 模型清单（ML-BOM）与密码清单（CBOM）。 |
| [usnistgov/oscal-content](https://github.com/usnistgov/oscal-content) | XSLT | NIST Public Domain (API: NOASSERTION) | 488 | 2026-12-23 | NIST 官方发布的机读 OSCAL 合规控制目录，收录 SP 800-53（含隐私控制族 PT）与 SP 800-171。 |
| [oscal-compass/compliance-trestle](https://github.com/oscal-compass/compliance-trestle) | Python | Apache-2.0 | 301 | 2026-12-22 | Linux Foundation OSCAL Compass 合规即代码工具链（Python/Apache-2.0），支持 GitOps 校验 OSCAL 文档。 |
| [w3c/gpc](https://github.com/w3c/gpc) | HTML | W3C Software & Document (API: NOASSERTION) | 254 | 2026-12-17 | W3C 官方全球隐私控制（Sec-GPC）浏览器退订信号规范，已获加州 CCPA/CPRA 等隐私法强制效力。 |
| [gemaraproj/gemara](https://github.com/gemaraproj/gemara) | Go | Apache-2.0 | 88 | 2026-12-22 | OpenSSF 托管 Gemara 机读治理框架（Go/Apache-2.0），打通监管条款、控制目录与策略自动评估。 |
| [w3c-cg/dpv](https://github.com/w3c-cg/dpv) | HTML | W3C Software & Document (API: NOASSERTION) | 88 | 2026-12-09 | W3C 数据隐私词表（DPV），提供覆盖 GDPR、EU AI Act 与全球隐私法律依据与数据类别的机读本体。 |

<!-- OSS_LIBS_END -->

## 相关工具
* 隐私
    * [Android 隐私沙盒](https://developer.android.google.cn/design-for-safety/privacy-sandbox) - 保护隐私同时为移动应用打造高效的个性化广告体验，[当前进度](https://developer.android.google.cn/design-for-safety/privacy-sandbox/progress-updates/latest)
    * [GDPR-checklist](https://github.com/privacyradius/gdpr-checklist) - GDPR的一个检查工具，目前看相对简单
    * [European web analytics services](https://european-alternatives.eu/category/web-analytics-services) - 隐私一个网页分析服务
    * [privacy tools](https://www.privacytools.io/) - 隐私相关工具合集
    * [CNIL GDPR tools](https://www.cnil.fr/en/gdpr-toolkit) - 主要是PIA相关的一些工具
    * [JP PIPA data mapping toolkit](https://www.ppc.go.jp/personalinfo/independent_effort/) - 日本PIPA提供的数据映射工具包

* 识别
    * [dataDog](https://www.datadoghq.com/product/sensitive-data-scanner/) - datadog敏感数据扫描，敏感数据包含token等
    * [gitGraber](https://github.com/hisxo/gitGraber) - git敏感信息内容扫描
    * [gitlab-watchman](https://github.com/PaperMtn/gitlab-watchman) - python版本的gitlab敏感信息识别
    * [SecretFinder](https://github.com/m4ll0k/SecretFinder) - python版本的敏感信息识别，侧重key、token等，正则可以直接借鉴
    * [sensitivity-detecto](https://github.com/DhilipSanjay/Detection-of-Sensitive-Data-Exposure-in-Images) - 图片敏感信息识别
    * [net-creds](https://github.com/DanMcInerney/net-creds) - 网络数据识别

* 脱敏
    * [Presidio (原 microsoft/presidio，已迁至 data-privacy-stack/presidio)](https://github.com/data-privacy-stack/presidio) - Python 开源 PII 识别与脱敏旗舰框架
    * [google homomorphic](https://github.com/google/fully-homomorphic-encryption) - google 同态加密
    * [google differential-privacy](https://github.com/google/differential-privacy) - google 差分隐私
    * [amnesia](https://amnesia.openaire.eu/) - 欧洲本地化的脱敏工具
    * [bytedance godlp](https://github.com/bytedance/godlp) - 头条 Go DLP（⚠️ **已归档 Archived**，仅作历史参考）
    * [ARX](https://github.com/arx-deidentifier/arx) - java开源的匿名化工具（[官网](https://arx.deidentifier.org/)）
    * [DataDefender](https://github.com/armenak/DataDefender) - java版本的识别，脱敏工具
    * [新加坡 pdpc](https://www.pdpc.gov.sg/news-and-events/announcements/2022/05/data-anonymisation-tool-now-available) - 新加坡官方的数据脱敏工具 | [详细说明](https://www.pdpc.gov.sg/-/media/Files/PDPC/PDF-Files/Advisory-Guidelines/Guide-to-Basic-Anonymisation-31-March-2022.ashx)
    * [Apache ShardingSphere](https://github.com/apache/shardingsphere) - 可以在JDBC层面进行数据脱敏

* 网络
    * [ipleak](https://ipleak.net/) - 检查IP泄露工具
    * [Browser Leaks](https://browserleaks.com/) - 检查浏览器泄露信息工具
    * [DNS Leaks](https://www.dnsleaktest.com/) - 检查DNS泄露信息工具

* 检索
    * [searx: Privacy-respecting metasearch engine](https://github.com/searx/searx) - 隐私防追踪检索引擎
    * [DuckDuckGo](https://duckduckgo.com/) - 非追踪检索

* 审计
    * [lynis](https://github.com/CISOfy/lynis) - 自动化安全审计工具，支持PCI，ISO等
    * [ICO AI审计工具包](./files/assets/ai-and-dp-risk-toolkit-v1_0.xlsx) - 英国ICO 人工智能和数据保护风险工具包
    * [Coupang Purchase & VAT Receipt Reconciler](https://coupang.metamirror.club/?utm_source=github&utm_medium=directory&utm_campaign=awesome_privacy_chinese_20261229) - 本地优先、零云端上传的韩国 Coupang 采购凭证与 VAT 增值税对账审计浏览器扩展（[Chrome Web Store v1.3.2](https://chromewebstore.google.com/detail/ogakjogenpophdfifgppijpebigeoinb?utm_source=github&utm_medium=directory&utm_campaign=awesome_privacy_chinese_20261229) / [官方 Release 与脱敏沙盒样板包](https://github.com/ldc861117/coupang-reconciler-site/releases/tag/v1.3.2)），纯浏览器端完成 10% 进项税分离与 Excel 导出

* 政策
    * [gihub policy](https://github.com/github/site-policy)  - github开源了所有的政策包
    * [Medium's Policies and Guidelines](https://github.com/Medium/medium-policy)  - 中小型的隐私政策包
    * [Employee IP](https://github.com/github/balanced-employee-ip-agreement/blob/main/Employee_IP_Laws.md)  - 员工IP和知识产权相关的法规

## 隐私新技术

* 隐私计算（privacy-preserving computation）
    * 综合
        * [隐语- secret flow](https://github.com/secretflow) 蚂蚁开源的隐私计算平台，[文档地址](https://secretflow.readthedocs.io/en/latest/)
        * [PrimiHub](https://github.com/primihub/primihub) 支持多方计算和隐私学习的一个开源平台
        * [百度点石隐私计算平台](https://dianshi.baidu.com/#/) 提供一站式隐私计算解决方案
    * 多方安全计算（MPC-Secure multi-party Computation）
        * [pysyft](https://github.com/OpenMined/PySyft) openMined开源的多方安全计算库，目前比较活跃
        * [TE-Encrypted](https://github.com/tf-encrypted/tf-encrypted) 阿里开源的基于Tensor Flow的多方安全计算
        * [mpc4j](https://github.com/alibaba-edu/mpc4j) 阿里开源的安全多方计算库
        * [fedlearner](https://github.com/bytedance/fedlearner) 头条的多方协作机器学习框架
        * [private join and compute](https://github.com/google/private-join-and-compute) google开源的多方安全计算库
    * 联邦学习（FL-Federated Learning）
        * [highflip](https://github.com/baidu/highflip) 百度2023年开源的解决联邦学习平台互通的顶层协议
        * [PaddleFL](https://github.com/PaddlePaddle/PaddleFL) 百度开源的基于paddlepaddle的联邦学习框架
        * [crypTen](https://github.com/facebookresearch/CrypTen) facebook开源的基于pytorch的联邦学习框架
        * [FateAI](https://github.com/FederatedAI/FATE) 微众发起的联邦学习工业级开源框架，目前比较活跃
        * [federated](https://github.com/tensorflow/federated) google开源的基于tensorflow的联邦学习框架
        * [FederatedScope](https://github.com/alibaba/FederatedScope) 阿里开源的联邦学习平台
        * [mindspore](https://github.com/mindspore-ai/mindspore) 华为开源的一个适用于云边端的新型开源学习训练和联邦学习的框架，比较活跃
        * [PyVertical](https://github.com/OpenMined/PyVertical) OpenMined 用于隐私保护、纵向联邦学习的框架
        * [openfl](https://github.com/intel/openfl) intel维护的一个联邦学习框架
    * 可信执行环境（TEE - Trusted Execution Environment）
        * [asylo](https://github.com/google/asylo) google发起的TEE框架
        * [kubeTEE](https://github.com/SOFAEnclave/KubeTEE) 蚂蚁开源的TEE框架
        * [ltzvisor](https://github.com/tzvisor/ltzvisor) tzvisor维护的一个轻量级TrustZone辅助管理程序
        * [incubator-teaclave](https://github.com/apache/incubator-teaclave) 百度发起的基于Intel SGX的通用安全计算平台，[简介链接](https://anquan.baidu.com/article/1317)
        * [incubator-teaclave-trustzone-sdk](https://github.com/apache/incubator-teaclave-trustzone-sdk) 百度Teaclave TrustZone SDK 是OP-TEE官方指定的Rust开发环境
    * 同态加密（HE-Homomorphic Encryption）
        * [SEAL](https://github.com/microsoft/SEAL) 微软开源的基于MIT协议的同态加密库
        * [lattigo](https://github.com/tuneinsight/lattigo) go语言实现的基于lattic的同态加密库
        * [Cupcake](https://github.com/facebookresearch/Cupcake) facebook实现的一个基于R的同态加密库
        * [openfhe](https://github.com/openfheorg/openfhe-development) 常见的FHE均有实现
        * [HElib](https://github.com/homenc/HElib) 13年开源的一个同态加密库
        * [HEHub GitHub](https://github.com/primihub/HEhub) 原语科技开源的同态加密库
        * [HEU](https://github.com/secretflow/heu) 隐语子项目——同态加密计算引擎
    * 零知识证明（ZKP-zero knowledge proof）
        * [noir](https://github.com/noir-lang/noir) - domain specific language for zero knowledge proofs
        * [zklab](https://zklabs.io/#welcome) - Auditing Services for projects built on the Ethereum platform


* 隐私存储
    * [immudb](https://github.com/codenotary/immudb)  零信任数据库，基于Merkle Tree来存储数据并保持其完整性
    * [opengauss 全密态数据库特性](https://docs.opengauss.org/zh/docs/3.0.0/docs/BriefTutorial/%E5%85%A8%E5%AF%86%E6%80%81%E6%95%B0%E6%8D%AE%E5%BA%93.html) 以及基于opengauss封装的[MogDB](https://docs.mogdb.io/zh/mogdb/v2.1/12-equality-query-in-a-fully-encrypted-database)

* 识别技术
    * [simhash](https://www.cs.princeton.edu/courses/archive/spring04/cos598B/bib/CharikarEstim.pdf) 正则匹配外高效数据识别的方式，[中文介绍](https://zhuanlan.zhihu.com/p/81026564)

* 加密货币
    * [oasis](https://oasisprotocol.org/)

* 端隐私技术
    * [android 隐私沙盒技术](https://developer.android.com/design-for-safety/ads)

* 体系学习和考试认证
    * CIPT认证
        * [证书简介]
        * [知识体系]
        * [扩展内容]
        * [chapter1-privacy 脑图](./files/CIPT/chapter1-privacy.png)
        * [chapter2-1 Engineer&Privacy 脑图](./files/CIPT/chapter2-1%20Engineer&%20Privacy.png)
        * [chapter2-2 Engineer&Privacy 脑图](./files/CIPT/chapter2-2%20Engineer%20&%20Privacy.png)

## 书籍

* 英文书籍
    * [data privacy and gdpr handbook](https://www.wiley.com/en-us/Data+Privacy+and+GDPR+Handbook-p-9781119594192)  - 数据隐私的历史介绍和隐私实践的一些看法
    * [data-privacy](https://www.manning.com/books/data-privacy) - 数据隐私介绍
    * [Proofs, Arguments, and Zero-Knowledge](https://people.cs.georgetown.edu/jthaler/ProofsArgsAndZK.pdf) - 2022 justin thaler
    * [A Graduate Course in Applied Cryptography](http://toc.cryptobook.us/book.pdf) - 2020 cryptography 相关的都有介绍
    * [guide to basic anonymisation](https://www.pdpc.gov.sg/-/media/Files/PDPC/PDF-Files/Advisory-Guidelines/Guide-to-Basic-Anonymisation-31-March-2022.ashx) - 2022 新加坡官方的脱敏指南
* 中文书籍
    * [联邦学习](https://book.douban.com/subject/35062813/)
    * [《Tor 解剖》(Anatomia di Tor / Onion Routing Anatomy)](https://github.com/aleff-github/onion-routing-anatomy/tree/main/book/zh-Hans) - 免费开源的 Tor 协议技术书籍，包含 20 个 Python 和 Docker 实验；中文版由 AI 翻译，尚未经母语者审校。
* 英文视频
    * [TED - Why Privacy Matters](https://www.ted.com/talks/glenn_greenwald_why_privacy_matters) - by Glenn Greenwald
    * [TED - Online Privacy Doesn't Exist](https://www.youtube.com/watch?v=LgWrD3EJ1Do) - 数据导致的意想不到的危险，作者：Denelle Dixon
    * [TED - Data is the new gold, who are the new thieves?](https://www.youtube.com/watch?v=XNF-rGiGb50) - 数据利用，作者：Tijmen Schep

## 微信公众号
关于隐私计算和数据安全的一些公众号，几乎都是周更常看的，如果链接失效，建议直接采用sogou搜索名称即可 [跳转搜索](https://weixin.sogou.com/weixin?type=1&s_from=input&query=%E6%95%B0%E6%8D%AE%E5%AE%89%E5%85%A8&ie=utf8&_sug_=n&_sug_type_=)

* 隐私计算联盟 - 信通院 -关于隐私计算交流的组织。[跳转关注](https://weixin.sogou.com/weixin?ie=utf8&s_from=input&_sug_=n&_sug_type_=&type=1&query=隐私计算联盟)
* 开放隐私计算 - 国内隐私计算交流的社区，更新频繁。[跳转关注](https://weixin.sogou.com/weixin?ie=utf8&s_from=input&_sug_=n&_sug_type_=&type=1&query=开放隐私计算)
* 数据安全与隐私计算 - 可隐数据实验室，政策和数据安全一些新闻。[跳转关注](https://weixin.sogou.com/weixin?ie=utf8&s_from=input&_sug_=n&_sug_type_=&type=1&query=数据安全与隐私计算)
* 数据安全推进计划 - 信通院关于数据安全推进的组织，会发一些专家文章。[跳转关注](https://weixin.sogou.com/weixin?ie=utf8&s_from=input&_sug_=n&_sug_type_=&type=1&query=数据安全推进计划)
* 数据安全共同体计划 - 信通院关于数据安全共同体的组织。[跳转关注](https://weixin.sogou.com/weixin?ie=utf8&s_from=input&_sug_=n&_sug_type_=&type=1&query=数据安全共同体计划)
* 车联网安全推进计划 - 信通院关于车联网的组织。[跳转关注](https://weixin.sogou.com/weixin?ie=utf8&s_from=input&_sug_=n&_sug_type_=&type=1&query=车联网安全推进计划)
* 数据安全治理技术 - 信息安全、秘钥算法等技术问题。[跳转关注](https://weixin.sogou.com/weixin?ie=utf8&s_from=input&_sug_=n&_sug_type_=&type=1&query=数据安全治理技术 )
* 网络安全与数据治理 - 华北计算机系统工程院 学术研究多一些。[跳转关注](https://weixin.sogou.com/weixin?ie=utf8&s_from=input&_sug_=n&_sug_type_=&type=1&query=网络安全与数据治理 )
* 信安协数据安全与隐私计算 - 上海信安协和隐私计算官方微信号。[跳转关注](https://weixin.sogou.com/weixin?ie=utf8&s_from=input&_sug_=n&_sug_type_=&type=1&query=信安协数据安全与隐私计算)
* 数据安全研究院 - 哈工大&奇安信数据安全研究院。[跳转关注](https://weixin.sogou.com/weixin?ie=utf8&s_from=input&_sug_=n&_sug_type_=&type=1&query=数据安全研究院)
* 阿里数据安全研究院 - 阿里的数据安全研究。[跳转关注](https://weixin.sogou.com/weixin?ie=utf8&s_from=input&_sug_=n&_sug_type_=&type=1&query=阿里数据安全研究院)
* 数据安全治理专委会 - 浙江省网络空间安全协会数据安全治理专委会公众号，会推送一些政策新闻等。[跳转关注](https://weixin.sogou.com/weixin?ie=utf8&s_from=input&_sug_=n&_sug_type_=&type=1&query=数据安全治理专委会)

## 重要会议
* 世界经济论坛
    * 23届：2023年1月，主题：“在分裂的世界中加强合作”，提出了[DFFT(Data Free Flow with Trust)](https://cn.weforum.org/whitepapers/data-free-flow-with-trust-overcoming-barriers-to-cross-border-data-flows)
* 数据安全治理峰会
    * 第2届：2023年1月，主题：“筑牢安全根基 促进数据利用”；主办方：信通院、通信标准协会
* 可信隐私计算峰会
    * 第1届：2022年12月，主题：“推进隐私计算互联互通，助力可信数据要素流通”；主办方：信通院、隐私计算联盟

## 落地实践
* 国内经验
    * [字节分布式数据治理的思路](https://mp.weixin.qq.com/s/eQCe3CWZ-h6z_hZJnQsULQ) 从问题出发，分布式自治
* 海外精要


## 网站外链

* github
    * [awesome-privacy](https://github.com/pluja/awesome-privacy) - 隐私相关软件
    * [awesome-privacy-on-blockchains](https://github.com/Mikerah/awesome-privacy-on-blockchains) - blockchain隐私相关内容
    * [awesome-security](https://github.com/sbilly/awesome-security) - 英文安全相关
    * [zero-knowledge-proofs](https://github.com/matter-labs/awesome-zero-knowledge-proofs) - 零知识证明相关内容
    * [awesome-sec-talks](https://github.com/PaulSec/awesome-sec-talks) - 安全相关的讲座，组织和会议
    * [awesome-threat-detection](https://github.com/0x4D31/awesome-threat-detection) - 英文攻击检测相关
    * [awesome-selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted) - 引文自托管服务相关
    * [Awesome-Federated-Learning-on-Graph-and-Tabular-Data](https://github.com/youngfish42/Awesome-Federated-Learning-on-Graph-and-Tabular-Data) - 联邦学习在图和表数据上的应用以及联邦学习开源框架和顶刊顶会上的论文
    * [Awesome-Federated-Machine-Learning](https://github.com/innovation-cat/Awesome-Federated-Machine-Learning/blob/master/README.md) - 联邦学习相关
    * [awesome-zk](https://github.com/ventali/awesome-zk) - 零知识证明英文资料
    * [Awesome Trustworthy Deep Learning](https://github.com/MinghuiChen43/awesome-trustworthy-deep-learning) - 可信深度学习相关文献列表
    * [dengbao-checklist](https://github.com/djbhnds/dengbao-checklist) - 等保 2.0（GB/T 22239-2019）二级/三级自查清单，198 条面向非技术读者的自查问题（标准通用要求抽取版），附整改建议与预算区间，JSON/CSV 机读格式
* 政府相关
    * [新加坡 pdpc](https://www.pdpc.gov.sg/) - 新加坡个人数据保护组织
    * [人民数保](https://pdc.peopleyun.cn/home) - 人民网提供的二次数据上链和确权、共享的平台，目前非常初期。 | [PDC白皮书](https://pdc.peopleyun.cn/dataSourceCentre?tabIndex=1)
    * [singpass](https://www.singpass.gov.sg/main) - 新加坡的政府个人数据存储网站，做的相对比较完整，类似于国内人民数保和韩国Mydata
* 标准相关网站
    * [OECD privacy](http://oecdprivacy.org/) - OECD 隐私官网
    * [W3C privacy](https://www.w3.org/Privacy/) - W3C隐私工作组
    * [berkeley privacy](https://ethics.berkeley.edu/privacy) - 伯克利关于隐私的一些指南
    * [pixelprivacy](https://pixelprivacy.com/resources/) - 在线隐私指南
    * [privacytools](https://www.privacytools.io/) - 隐私指南：使用加密和隐私工具对抗监视
* 新闻相关网站
    * [spreadprivacy](https://spreadprivacy.com/) -duckduckgo官方blog
    * [OWASP Top Ten](https://owasp.org/www-project-top-ten/) - top 10 web security risk
    * [网安](https://www.wangan.com/) - 网络安全相关资讯
    * [FreeBuf](https://www.freebuf.com/) - 网络安全行业门户
* 技术趋势相关
    * [gartner five trends in privacy through 2024](https://www.gartner.com/en/newsroom/press-releases/2022-05-31-gartner-identifies-top-five-trends-in-privacy-through-2024)
