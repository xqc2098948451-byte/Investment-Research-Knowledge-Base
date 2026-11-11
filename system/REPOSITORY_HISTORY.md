# 2026-11-11迁移前README历史快照

> 本文件仅为旧目录、迁移来源和研究更新历史的审计存档；**当前导航以[首页](../README.md)为准**。以下链接已换成对应新正文。

# 投资研究知识库｜研究框架、产业周期与专题档案

## 独立仓库身份与治理边界

Repository: [xqc2098948451-byte/Investment-Research-Knowledge-Base](https://github.com/xqc2098948451-byte/Investment-Research-Knowledge-Base)

Repository role: `EVOLVING_RESEARCH_KNOWLEDGE_BASE`

本仓库是独立演进的投资研究知识库，不是 `PRODUCT_REQUIREMENTS_AUTHORITY`，也不是 Personal-Asset-Management 的 runtime dependency；该产品的 build / test / deploy 不依赖本仓库实时可访问性。

研究不会自动改变资产配置、风险阈值、策略 defaults、product / business / frontend baseline、Architecture、Implementation Plan 或 WU / DAG。研究结论需要进入产品规则时，必须回到 [Personal-Asset-Management](https://github.com/xqc2098948451-byte/Personal-Asset-Management)，通过明确 Owner decision 及适用 BCR / ACR / IPCR；研究 commit 本身不授予产品变更、实现、部署或自动交易权限。

当前研究资料不构成投资建议，不代表自动交易授权。

迁移来源为 Personal-Asset-Management exact main `a245b102057a3cfed59e8ace6cf2a3772913cb23` 的 `docs/investment-framework/`；使用 `git subtree split` 保留 19 笔相关提交。原始迁移快照 `7d25166d2d59acf8e43c74e7018e5a04b98719fe` 的 12 个文件与源子树逐 blob / SHA-256 完全相同；迁移后的首次治理提交仅补充仓库身份与治理链接；后续研究正文改动以 Git 历史记录为准。

> 建立日期：2026-10-06  
> 定位：长期维护的投资思想、周期判断、AI 产业研究与风险监测知识库。

## 核心命题

这套框架不以预测市场顶部、底部或危机发生日期为目标，而是回答四个问题：

1. 当前处于什么周期阶段？
2. 系统正在变得更强还是更脆弱？
3. 哪些资产具有毁灭性尾部风险？
4. 如何在不被淘汰的前提下，保留对极端正收益事件的暴露？

以下属于**概念与机制提示**，不是可以直接加总或计算危机概率的定量方程：

```
长期方向正确 ≠ 当前价格正确
技术革命真实 ≠ 资产价格合理
泡沫 ≈ 时间错配 + 价格错配 + 融资错配
系统性危机 ≈ 泡沫 + 杠杆 + 期限错配 + 流动性错配
周期不是日历：历史提供反馈机制，不提供必然的危机时点
```

## 持续演化的研究工作流（04阶段性专题试点）

**阅读路径**：先看[04研究快照与研究地图](../research/04-ai-technology-commercialization-and-capital-cycles.md#研究快照截至2026-11-11)，了解当前实际覆盖的领域、证据与争议；再进入对应章节的局部机制与因果图 → 在[04第9节问题池](../research/04-ai-technology-commercialization-and-capital-cycles.md#9-投资研究提问与监测)追踪待解问题 → 在[05](../system/05-risk-monitoring-and-stress-testing.md#p-2026-11-11ai持仓集中资本开支兑现与信用传染联合前瞻指标)核对观测数据 → 在[06](../system/06-dated-investment-research-theses.md)回看不同日期的判断与修订。

**维护规则**：04并非通用经济学分析框架；新问题先登记研究领域、日期、证据与不同解释，必要时扩展研究范围，而非强行归入既有因果图。局部研究结论成熟后再修订相应专题；03及其他文章不在本次重绘。详见[AGENTS维护规范](../AGENTS.md#4a-可演进的研究总图与问题池2026-11-11试点)。

## 文件索引

仓库研究文章统一编号为 **01—10**。编号按研究逻辑排列，不再反映原始创建时间；章节内部的阅读顺序、嘉宾序号及历史判断编号维持原义。

| 编号 | 文章标题 | 核心职责 |
| --- | --- | --- |
| 01 | [投资哲学与风险纪律](../system/01-investment-philosophy-and-risk-principles.md) | 投资原则、资本生存、估值与杠杆纪律 |
| 02 | [《周期真实义》陪读与通用经济分析框架](../reading/02-cycle-reading-and-economic-research-framework.md) | 已读八篇、工业化/资本/库存/利润与全球经济框架 |
| 03 | [金融周期与资产负债表风险](../research/03-financial-cycles-and-balance-sheet-risks.md) | 金融风险传播、再通胀/汇率、名义增长与主权债务动态 |
| 04 | [AI产业与资本周期：阶段性研究、问题进展与风险传导](../research/04-ai-technology-commercialization-and-capital-cycles.md) | 快照优先：产业、资本开支、股权与信用、宏观财政；历史比较和问题池独立保留 |
| 05 | [风险监测指标与压力测试](../system/05-risk-monitoring-and-stress-testing.md) | 股权持仓与杠杆、项目进度、偿债压力和财政传导的前瞻指标 |
| 06 | [投资研究判断：历史版本与待验证假设](../system/06-dated-investment-research-theses.md) | 42条按日期保存的历史判断、反证条件与修订 |
| 07 | [清华五道口论坛（2026）：宏观政策与债务研究](../research/07-wudaokou-forum-macro-policy-2026.md) | 17位嘉宾发言讨论、综合及宏观政策假设 |
| 08 | [《大国大城》陪读：空间经济与主权债务](../reading/08-great-cities-spatial-economics-and-debt.md) | 陪读已结项（已读前七章，后两章未读）；空间集聚、人口迁移、城市治理与地方财政 |
| 09 | [金融街论坛（2026）：利率、债券与红利资产](../research/09-financial-street-forum-rates-bonds-dividends-2026.md) | 政策利率、流动性工具、国债与低波红利 |
| 10 | [《黑天鹅》陪读：逐章阅读优先级与不确定性研究](../reading/10-black-swan-reading-plan-and-uncertainty.md) | 序言及第1—5章已读、完成复盘；第五章证实偏差与证据权衡；第6—18章阅读安排 |

**推荐阅读路径**：原则[01](../system/01-investment-philosophy-and-risk-principles.md) → 经济机制[02](../reading/02-cycle-reading-and-economic-research-framework.md) → 金融风险[03](../research/03-financial-cycles-and-balance-sheet-risks.md) → AI与产业[04](../research/04-ai-technology-commercialization-and-capital-cycles.md) → 可观测指标[05](../system/05-risk-monitoring-and-stress-testing.md) → 历史判断[06](../system/06-dated-investment-research-theses.md)；07—10按研究专题查阅（10包含《黑天鹅》已读序言、第1—5章复盘及第6—18章阅读计划）。

**重编号对照（2026-10-28）**：旧01→新01，旧06a→新02，旧06→新03，旧02→新04，旧04→新05，旧05→新06，旧07→新07，旧11→新08，旧12→新09。2026-10-27以前删除的**旧09 OpenAI公司战略专题**不是现在的新09；旧03/08/10在AI合并前的文件亦不等于现在的03/08。旧文件名的历史来源见Git提交记录。

[AGENTS维护规则](../AGENTS.md)负责研究归属、历史版本和链接校验；README只提供导航，不重复研究正文。

## 研究更新索引

本表只记录结构或研究内容的增量。阶段性结论的有效性必须以其原始证据日期和验证状态判断，而不是以README更新日期判断。

| 日期 | 更新内容 | 研究入口 |
| --- | --- | --- |
| 2026-11-11 | 04全篇结构v1.3：借鉴CFA、Cochrane、Diátaxis及渐进展示方法，按研究快照—产业—投资—融资—宏观—历史反例—开放问题—证据重排文章；保留原1—10章节标题、14个索引ID及历史判断 | [04研究快照](../research/04-ai-technology-commercialization-and-capital-cycles.md#研究快照截至2026-11-11)、[04阅读导航](../research/04-ai-technology-commercialization-and-capital-cycles.md#阅读顺序) |
| 2026-11-11 | 宏观再通胀、主权债务与AI研究串联，新增判断35—42；04经历v1.0主图、v1.1视觉优化，并在v1.2明确改为**特定时期的研究地图与进度档案**，保留局部因果图、历史证据和问题池。 | [03 名义债务与汇率](../research/03-financial-cycles-and-balance-sheet-risks.md)、[04 AI融资与现金流](../research/04-ai-technology-commercialization-and-capital-cycles.md)、[05 P节联合监测](../system/05-risk-monitoring-and-stress-testing.md)、[06 判断35—42](../system/06-dated-investment-research-theses.md) |
| 2026-11-01 | 《黑天鹅》第五章已读：心理学证据与证实偏差、反例的评价尺度、证伪意识与证据评价能力 | [10 第十三节](../reading/10-black-swan-reading-plan-and-uncertainty.md#十三2026-11-01第五章不能只靠过去的经验来判断证实偏差与证据权衡已读复盘) |
| 2026-11-01 | 《黑天鹅》第四章已读：火鸡归纳问题、历史证据支持范围、扩大样本与识别结构性风险的独立讨论 | [10 第十二节](../reading/10-black-swan-reading-plan-and-uncertainty.md#十二2026-11-01第四章1001天如何避免成为失败者火鸡问题与历史证据边界已读复盘) |
| 2026-10-29 | 《黑天鹅》第三章《极端斯坦与平均斯坦》已读：两种随机世界的定义、极端值影响与统计适用边界 | [10 第十一节](../reading/10-black-swan-reading-plan-and-uncertainty.md#十一2026-10-29第三章极端斯坦与平均斯坦定义特点及统计含义已读复盘) |
| 2026-10-29 | 《黑天鹅》第二章《出版业中的黑天鹅》已读、略读完成：作家成功的案例与事后解释的关系 | [10 第十节](../reading/10-black-swan-reading-plan-and-uncertainty.md#十2026-10-29第二章出版业中的黑天鹅作家成功故事与事后解释) |
| 2026-10-29 | 《黑天鹅》第一章《自我欺骗的人类》已读并完成复盘：以三重迷雾为核心，保留模型适用边界的独立分析 | [10 第九节](../reading/10-black-swan-reading-plan-and-uncertainty.md#九2026-10-29第一章自我欺骗的人类三重迷雾与模型边界已读复盘) |
| 2026-10-29 | 《黑天鹅》序言已读：历史跳跃与事后解释、结构性脆弱性、历史机制识别边界及风险管理价值；正文各章仍未读 | [10 第八节](../reading/10-black-swan-reading-plan-and-uncertainty.md#八2026-10-29序言复盘从历史不可预测性到风险管理) |
| 2026-10-29 | 新增《黑天鹅》18章精读、选读、略读分级及序言、后记安排；明确为阅读计划而非已读总结 | [10《黑天鹅》陪读](../reading/10-black-swan-reading-plan-and-uncertainty.md) |
| 2026-10-29 | 《大国大城》陪读正式结项：已读前七章形成最终机制总结，第八、九章未读；不再继续逐章精读 | [08 第16节](../reading/08-great-cities-spatial-economics-and-debt.md#16-2026-10-29已读七章的最终综合总结与陪读结项) |
| 2026-10-29 | 《大国大城》第七章与阶段性收束：外来人口的社会收益和财政成本、宜居与土地环境约束；已读七章，暂不继续逐章精读 | [08 第15—16节](../reading/08-great-cities-spatial-economics-and-debt.md#15-2026-10-29第七章城市化之辩外来人口与宜居城市) |
| 2026-10-29 | 《大国大城》第六章：全球城市比较、东京与上海及城市规模推断的适用边界 | [08 第14节](../reading/08-great-cities-spatial-economics-and-debt.md#14-2026-10-29第六章全球视野下的大城市国际比较与上海发展) |
| 2026-10-28 | 九篇研究文章统一重命名与编号为01—09，并更新所有引用 | [文章目录](../README.md)、[维护规则](../AGENTS.md) |
| 2026-10-28 | 《周期真实义》来源梳理：旧06a（现02）增加跨篇框架；旧06（现03）聚焦书外金融周期 | [02](../reading/02-cycle-reading-and-economic-research-framework.md)、[03](../research/03-financial-cycles-and-balance-sheet-risks.md)、[AGENTS](../AGENTS.md) |
| 2026-10-28 | 全库导航与研究分工、合并残留引用、历史判断版本、信用风险双表口径及政策指标去重 | [04](../research/04-ai-technology-commercialization-and-capital-cycles.md)、[05](../system/05-risk-monitoring-and-stress-testing.md)、[06](../system/06-dated-investment-research-theses.md)、[AGENTS](../AGENTS.md) |
| 2026-10-27 | 合并AI技术、跨产业生命周期、历史技术革命、CapEx与信用研究；删除旧09 OpenAI战略专题 | [04 合并专题](../research/04-ai-technology-commercialization-and-capital-cycles.md) |
| 2026-10-27 | 清理跨文档重复机制、重复监测清单及专题前置摘要；保留历史判断和逐章笔记 | [去重维护规则](../AGENTS.md)、[07](../research/07-wudaokou-forum-macro-policy-2026.md)、[08](../reading/08-great-cities-spatial-economics-and-debt.md) |
| 2026-10-27 | 《大国大城》第五章：大城市就业包容性与扩张治理 | [08 第13节](../reading/08-great-cities-spatial-economics-and-debt.md) |
| 2026-10-26 | 金融街论坛：政策利率、国债与红利资产机制 | [09 专题](../research/09-financial-street-forum-rates-bonds-dividends-2026.md)、[05 O节](../system/05-risk-monitoring-and-stress-testing.md) |
| 2026-10-20 | 《周期真实义》八篇按阅读顺序归档；当时的跨篇机制于2026-10-28归并到现02 | [02 逐章与跨篇框架](../reading/02-cycle-reading-and-economic-research-framework.md) |
| 2026-10-20 | 《大国大城》专题与主权债务制度辨析启动 | [08 专题](../reading/08-great-cities-spatial-economics-and-debt.md) |
| 2026-10-19 | 五道口论坛17位已讨论嘉宾完成逐人复盘和横向综合 | [07 第3、9节](../research/07-wudaokou-forum-macro-policy-2026.md) |
| 2026-10-18 | 技术革命商业化、股市价格与AI阶段复核（旧10在此前并入现04） | [04 第2、7节](../research/04-ai-technology-commercialization-and-capital-cycles.md)、[06 判断31](../system/06-dated-investment-research-theses.md) |
| 2026-10-08 | 跨产业比较并入现04；已删除的旧09公司战略争论只保留在现06历史版本 | [04 第8节](../research/04-ai-technology-commercialization-and-capital-cycles.md)、[06 判断23—25](../system/06-dated-investment-research-theses.md) |
| 2026-10-08 | AI股债、间接杠杆、表外责任与监测 | [04 第6节](../research/04-ai-technology-commercialization-and-capital-cycles.md)、[05 N节](../system/05-risk-monitoring-and-stress-testing.md) |

各文件内容归属及更新规范以 [AGENTS.md](../AGENTS.md) 为准；重排只改变文章组织及引用，不改变研究判断形成时点或产品权限。

## 总体投资路径

基础设施驱动型技术革命**可能**经历“技术突破 → 资本扩张 → 商业模式试错 → 投资回报分化 → 产能调整 → 新应用成熟”；阶段可重叠、倒序或不发生出清，不能据此推算交易时点。

AI应用、跨技术革命商业化、CapEx、估值和信用统一见 [04](../research/04-ai-technology-commercialization-and-capital-cycles.md)；风险监测见 [05](../system/05-risk-monitoring-and-stress-testing.md)，阶段性判断见 [06](../system/06-dated-investment-research-theses.md)，投资纪律见 [01](../system/01-investment-philosophy-and-risk-principles.md)。

## 使用原则

本知识库区分四种内容：

- **事实**：可验证的财务、宏观、行业数据。
- **推论**：由事实推导出的判断。
- **假设**：尚未验证、需要持续观察的观点。
- **规则**：经过讨论后形成的投资纪律。

任何重要观点以后都应标注日期，并保留旧版本，避免用事后信息覆盖当时判断。
