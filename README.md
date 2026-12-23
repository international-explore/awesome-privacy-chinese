# [WIP]国内隐私技术交流 [![Awesome](https://awesome.re/badge-flat.svg)](https://awesome.re) [![License](https://img.shields.io/github/license/international-explore/awesome-privacy-chinese.svg?color=green)](https://github.com/international-explore/awesome-privacy-chinese/blob/main/LICENSE) ![](https://img.shields.io/github/last-commit/international-explore/awesome-privacy-chinese)

> 旨在收集和分享隐私合规相关的一些领域知识和技术信息，涵盖且不限于法律法规、业内白皮书、隐私计算技术、相关创业企业、基础概念、词汇等。

## 内容目录
* 领域知识
    * [⚖️ 隐私法规](#隐私法规) - 全球主要隐私法规收集
    * [🏛️ 重要机构](#隐私组织) - 全球主要隐私相关重要机构和组织
    * [⭐ 隐私白皮书](#相关白皮书) - 隐私保护和数据安全相关白皮书
    * [🔒 隐私创业企业](#隐私创业企业) - 隐私相关创业企业
    * [🏢 大厂隐私中心](#大厂隐私中心) - 各大厂的隐私中心，设计理念和宗旨
    * [🔭 隐私基础概念](./principles.md) - 隐私设计的相关的基础概念、最佳实践、相关模型
    * [📙 隐私基础词汇](./glossary.md) - 隐私相关的一些基础英语简称和单词
    * [📐 合规资料库(可核验)](./compliance/) - 法规原文归档 + 逐字可核验引文 + 机读义务表(75 份归档 / 135 条引文)
    * [🗞️ 相关新闻](./news.md) - 隐私相关时事新闻收集
        * [2023年01月](./news/202301.md)
        * [2023年02月](./news/202302.md)
        * [2023年03月](./news/202303.md)
        * [2023年04月](./news/202304.md)
        * [2023年05月](./news/202305.md)
        * [2023年06月](./news/202306.md)
        * [2023年07月](./news/202307.md)
        * [2023年08月](./news/202308.md)
        * [2022年 新闻归档和汇总](./news/2022_ALL.md)
* 技术工具
    * [🚀 隐私新技术](#隐私新技术) - 隐私相关的新技术，隐私计算、隐私检测等
    * [🔨 工具收集](#相关工具) - 隐私相关的一些工具
    * [📘 相关书籍](#书籍) - 隐私相关书籍推荐
    * [💬 相关公众号](#微信公众号) - 隐私和安全相关公众号
    * [🐾 落地实践](#落地实践) - 不错的落地实践
    * [📎 网站外链](#网站外链) - 隐私相关重要新闻、资源外链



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
* [PDPB](https://www.meity.gov.in/writereaddata/files/Personal_Data_Protection_Bill,2018.pdf) | 印度的隐私保护法，2018年更新
* [PDPA](https://www.pdpc.gov.sg/Overview-of-PDPA/The-Legislation/Personal-Data-Protection-Act) - 新加坡的个人隐私保护法
* [PoPIA](https://www.justice.gov.za/inforeg/legal/InfoRegSA-act-2013-004.pdf) - 南非的隐私保护法，颁布于2013年
* [HIPAA](https://www.hhs.gov/hipaa/index.html)- 美国针对医疗和保险行业的隐私保障法规，于1996颁布 | [developers guide](https://github.com/truevault/hipaa-compliance-developers-guide)
* [ADPPA](https://thehill.com/policy/technology/3522026-why-a-bipartisan-data-privacy-proposal-faces-an-uphill-battle/)- 美国数据隐私和保护法案，20220606发布草案
* [FERPA](https://www2.ed.gov/policy/gen/guid/fpco/ferpa/index.html) - 家庭教育隐私保护的法案
* [Privacy Art 1988](https://www.oaic.gov.au/privacy/the-privacy-act) - 澳大利亚隐私法案
* [PDPA](https://thainetizen.org/wp-content/uploads/2019/11/thailand-personal-data-protection-act-2019-en.pdf) - 泰国个人数据保护法，20220607生效

### 重要国内法规和条例

> 本节只列骨架与施行日。**逐条的义务、门槛、期限与原文归档见 [合规资料库](./compliance/)** —— 那里每条事实都附来源原文的逐字引文,并由脚本校验。

**法律**
* [《中华人民共和国个人信息保护法》- 2021/11/01 施行](http://www.npc.gov.cn/npc/c2/c30834/202108/t20210820_313088.html) | [个保法十大亮点](https://mp.weixin.qq.com/s/EOEYNAeG5Cxq3e3G4Mk87g) | [个保法专家解读](https://mp.weixin.qq.com/s/8-CTTz2Iv4bOlCbPbvNl5w)
* [《中华人民共和国数据安全法》- 2021/09/01 施行](https://www.gov.cn/xinwen/2021-06/11/content_5616919.htm) | [数据安全法解读](http://www.cac.gov.cn/2021-06/15/c_1625341228851523.htm)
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
* 官方政策问答(最贴近实务的解释,持续更新):[2025/04](https://www.cac.gov.cn/2025-04/09/c_1745906286623776.htm) · [2025/10](https://www.cac.gov.cn/2025-10/31/c_1763633376984070.htm) · [2026/01](https://www.cac.gov.cn/2026-01/30/c_1771505108953002.htm) · [2026/07](https://www.cac.gov.cn/2026-07/24/c_1786638883119336.htm)

**合规审计与负责人**
* [《个人信息保护合规审计管理办法》- 2025/05/01 施行](https://www.cac.gov.cn/2025-02/14/c_1741233507681519.htm)(令第18号)| [实施答记者问](https://www.cac.gov.cn/2025-05/27/c_1750056480898746.htm)
  * 处理超 1000 万人每两年至少一次;100 万–1000 万每三或四年;不超 100 万每五年([2026/04 政策问答](https://www.cac.gov.cn/2026-04/29/c_1779200509387274.htm))。
* [《关于开展个人信息保护负责人信息报送工作的公告》- 2025/07/18](https://www.cac.gov.cn/2025-07/18/c_1754553420421538.htm) —— 处理 100 万人以上须在 30 个工作日内向**设区的市级**网信部门报送;存量截止 2025/08/29。
* [《网络数据安全风险评估办法》- 2026/08/20 施行](https://www.cac.gov.cn/2026-08/20/c_1788889498173657.htm) —— 重要数据处理者年度风评完成后 **20 个工作日**内报送。
* 通过认证的审计专业机构名单:[第一批 13 家(2025/10)](https://www.cac.gov.cn/2025-10/21/c_1762768277043600.htm) · [第二批 14 家(2026/03)](https://www.cac.gov.cn/2026-03/26/c_1776261043648542.htm)

**人工智能与新兴技术**
* [《生成式人工智能服务管理暂行办法》- 2023/08/15 施行](https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm)(七部门令第15号)—— 通过 API 等**可编程接口**对外提供即落入「提供者」;未向境内公众提供则不适用。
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
   * [《信息安全技术-个人信息安全桂发》- 2020/10/01](https://www.tc260.org.cn/piss/files/zwb.pdf) | 9.8 跨境的相关标准和规范，无内容
   * [《海南自由贸易港建设总体方案》- 2020/06/01](http://www.gov.cn/zhengce/2020-06/01/content_5516608.htm) | 国务院文件，2025年前便利数据跨境传输，上海自贸规定类似
   * [《网络安全法》- 2017/06/01](http://www.cac.gov.cn/2016-11/07/c_1119867116.htm) | 十二条和三十七条牵涉出境
   * [《澄清域外合法使用数据法案》- CLOUD 法案](https://www.congress.gov/bill/115th-congress/house-bill/4943) | 美国政府授权执法机构可以调取境外存储信息
   * [《隐私盾协议》-EU-US Privacy Shield](https://www.privacyshield.gov/welcome) | 2016年安全港协议失效后，欧盟和美国采用的跨境协议，2020时效
   * [《安全港协议》-Safe Harbor](https://www.ftc.gov/news-events/news/public-statements/useu-safe-harbor-agreement-what-it-what-it-says-about-future-cross-border-data-protection) | 2000年美国与欧盟的跨境协议，2015斯诺登时间后被判无效
   * [新加坡 PDPA](https://www.pdpc.gov.sg/Overview-of-PDPA/The-Legislation/Personal-Data-Protection-Act) | 出境到第三国需要签订合同
   * [日本 APPI](https://www.cas.go.jp/jp/seisaku/hourei/data/APPI.pdf) | 提出了“基于信任的数据自由流通-DFFT”机制
   * [俄罗斯 PDL](http://publication.pravo.gov.ru/Document/View/0001202012300044) | 公民个人数据必须本地化存储
   * [印度 PDPB](https://www.meity.gov.in/writereaddata/files/Personal_Data_Protection_Bill,2018.pdf) | 本地化政策收美国阻拦，目前仅支付数据本地化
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
  * [欧洲《人工智能法案》EU AI Act- 2022/05](https://artificialintelligenceact.eu/) | [timeline](https://www.accessnow.org/the-eu-ai-act-proposal-a-timeline/)
  * [《互联网信息服务算法推荐管理规定》 - 2022/03/01](http://www.cac.gov.cn/2022-01/04/c_1642894606364259.htm) | [官方解读](https://mp.weixin.qq.com/s/z6lPpeZ5RJXAeMjo7l2NGA)
  * [《互联网信息服务深度合成管理规定》 - 2022/12/11](https://mp.weixin.qq.com/s/smtBcuXZzC6K1QYp90lCCA) | [官方答记者问](https://mp.weixin.qq.com/s/qFWNV52YoiVYqQSecOEyCQ)

  #### 推荐数字广告相关
  * [欧洲《数字市场法案》(DMA) - 2022/10](https://digital-strategy.ec.europa.eu/en/policies/digital-services-act-package)
  * [欧洲《数字服务法案》(DSA) - 2022/10](https://competition-policy.ec.europa.eu/sectors/ict/dma_en)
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
* [ISO 27001:2013](https://www.iso.org/standard/54534.html) - 侧重信息安全，针对信息安全的管理体系、要求和风险处置等
* [ISO 27701:2019](https://www.iso.orgs/standard/71670.html)- 侧重隐私安全，在可识别信息控制者和个人可识别信息处理者进行规范和指导，一般和27001一起过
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
    * [ENISA - European Union Agency for Network and Information Security](https://www.enisa.europa.eu/topics/data-protection)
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
    * [cookiepro - cookie解决方案](https://www.cookiepro.com/) | 理念：get cookie complaince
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
    * [星云clustar - 数据高效融合](https://www.sudoprivacy.com/) | 理念：数融有道 数智无界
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

## 相关工具
* 隐私
    * [Android 隐私沙盒](https://developer.android.google.cn/design-for-safety/privacy-sandbox) - 保护隐私同时为移动应用打造高效的个性化广告体验，[当前进度](https://developer.android.google.cn/design-for-safety/privacy-sandbox/progress-updates/latest)
    * [GDPR-checklist](https://github.com/privacyradius/gdpr-checklist) - GDPR的一个检查工具，目前看相对简单
    * [website-evidence-collector](https://github.com/EU-EDPS/website-evidence-collector) - EDPS的网页收集和隐私分析服务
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
    * [microsoft presidio](https://microsoft.github.io/presidio/) - 微软presidio（python），提供识别和脱敏能力
    * [google homomorphic](https://github.com/google/fully-homomorphic-encryption) - google 同态加密
    * [google differential-privacy](https://github.com/google/differential-privacy) - google 差分隐私
    * [amnesia](https://amnesia.openaire.eu/) - 欧洲本地化的脱敏工具
    * [bytedance godlp](https://github.com/bytedance/godlp) - 头条go dlp，目前能力比较初级
    * [ARX](https://github.com/arx-deidentifier/arx) - java开源的匿名化工具（[官网](https://arx.deidentifier.org/)）
    * [DataDefender](https://github.com/armenak/DataDefender) - java版本的识别，脱敏工具
    * [新加坡 pdpc](https://www.pdpc.gov.sg/news-and-events/announcements/2022/05/data-anonymisation-tool-now-available) - 新加坡官方的数据脱敏工具 | [详细说明](https://www.pdpc.gov.sg/-/media/Files/PDPC/PDF-Files/Advisory-Guidelines/Guide-to-Basic-Anonymisation-31-March-2022.ashx)
    * [Apache ShardingSphere](https://github.com/apache/shardingsphere) - 可以在JDBC层面进行数据脱敏
    * [office-pdf-local-fidelity-benchmark](https://github.com/Sophon-LLC/office-pdf-local-fidelity-benchmark) - MIT开源PDF涂黑脱敏漏字、Info/XMP元数据残留与本地OOXML保真度测试基准及零上传检测工具（[在线零上传检测器](https://sophon-llc.github.io/office-pdf-local-fidelity-benchmark/)）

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

* 政策
    * [gihub policy](https://github.com/github/site-policy)  - github开源了所有的政策包
    * [Medium's Policies and Guidelines](https://github.com/Medium/medium-policy)  - 中小型的隐私政策包
    * [Employee IP](https://github.com/github/balanced-employee-ip-agreement/blob/main/Employee_IP_Laws.md)  - 员工IP和知识产权相关的法规

## 隐私新技术

* 隐私计算 （pricacy-preserving computation）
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
        * [OpenHealth](https://github.com/QibingLee/OpenHealth) openmined开源的一个联邦学习框架
    * 可信执行环境（FEE-Trusted Execution Environment）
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
    * 第2届：2023年1月，主题：“筑牢安全根基 促进数据利用”；主办反：信通院、通信标准协会
* 可信隐私计算峰会
    * 第1届：2022年12月，主题：“推进隐私计算互联互通，助力可信数据要素流通”；主办反：信通院、隐私计算联盟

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
