# 投资研究知识库｜框架、证据与周期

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

## 文件索引

**使用路径**：先阅读 [01 投资哲学](./01-investment-philosophy.md) 明确风险与生存纪律；研究工业化和宏观经济时，从 [06a《周期真实义》八篇笔记及跨篇通用研究框架](./06a-cycle-true-meaning-chapter-notes.md)出发，理解一般研究方法的来源，再阅读 [06 书外金融周期扩展](./06-macro-cycle-framework.md)。研究AI见 [02](./02-ai-development-cycle.md)，风险指标见 [04](./04-risk-monitoring.md)，各日期的研究判断见 [05](./05-current-theses.md)。陪读与论坛研究均须保留来源，不自动成为投资纪律。

| 研究层级 | 文件入口 | 负责内容 |
| --- | --- | --- |
| 投资原则 | [01 投资哲学](./01-investment-philosophy.md) | 生存纪律、风险约束、凸性与估值意识 |
| 技术与产业 | [02 AI及技术革命](./02-ai-development-cycle.md) | AI技术/应用、技术革命史、跨产业比较、商业化、CapEx、估值与信用传播 |
| 监测与压力测试 | [04 风险监测](./04-risk-monitoring.md) | 事前可观察指标、口径、偿付能力和流动性压力测试 |
| 历史判断 | [05 阶段性判断版本](./05-current-theses.md) | 判断1—34的日期、竞争性假设及反证条件 |
| 书籍陪读与通用经济研究 | [06a《周期真实义》](./06a-cycle-true-meaning-chapter-notes.md) | 八篇已读文章逐篇复盘，以及从阅读中提炼的结构、资本、库存、利润与全球经济通用分析框架 |
| 书外金融研究延伸 | [06 金融周期与资产负债表风险](./06-macro-cycle-framework.md) | 独立扩展的金融周期脆弱性、危机触发、政策救助、股权债权风险传染 |
| 论坛研究 | [07 五道口经济学家论坛](./07-wudaokou-2026-policy-cycle-notes.md) | 17位嘉宾逐人归因、宏观政策假设与综合 |
| 书籍陪读 | [11《大国大城》](./11-spatial-economics-regional-imbalances-and-sovereign-debt.md) | 已读五章、空间集聚及财政/货币制度辨析 |
| 政策研究 | [12 金融街论坛](./12-financial-street-forum-2026-rates-bonds-dividends.md) | 利率制度、债市流动性工具、国债与低波红利 |
| 维护规范 | [AGENTS](./AGENTS.md) | 文档归属、事实日期、去重、治理边界 |

**编号说明**：文件编号是历史稳定标识，不代表连续阅读顺序。原03/08/10已合并为02，09已删除；为维护链接不重排其余文件编号。历史提交仍可追溯。

## 研究更新索引

本表只记录结构或研究内容的增量。阶段性结论的有效性必须以其原始证据日期和验证状态判断，而不是以README更新日期判断。

| 日期 | 更新内容 | 研究入口 |
| --- | --- | --- |
| 2026-10-28 | 《周期真实义》来源梳理：06a增加跨篇通用经济框架；06聚焦书外金融周期，修正全库归属与引用 | [06a](./06a-cycle-true-meaning-chapter-notes.md)、[06](./06-macro-cycle-framework.md)、[AGENTS](./AGENTS.md) |
| 2026-10-28 | 全库导航与研究分工、合并残留引用、历史判断版本、信用风险双表口径及政策指标去重 | [02](./02-ai-development-cycle.md)、[04](./04-risk-monitoring.md)、[05](./05-current-theses.md)、[AGENTS](./AGENTS.md) |
| 2026-10-27 | 合并AI技术、跨产业生命周期、历史技术革命、CapEx与信用研究；删除09 | [02 合并专题](./02-ai-development-cycle.md) |
| 2026-10-27 | 清理跨文档重复机制、重复监测清单及专题前置摘要；保留历史判断和逐章笔记 | [去重维护规则](./AGENTS.md)、[07](./07-wudaokou-2026-policy-cycle-notes.md)、[11](./11-spatial-economics-regional-imbalances-and-sovereign-debt.md) |
| 2026-10-27 | 《大国大城》第五章：大城市就业包容性与扩张治理 | [11 第13节](./11-spatial-economics-regional-imbalances-and-sovereign-debt.md) |
| 2026-10-26 | 金融街论坛：政策利率、国债与红利资产机制 | [12 专题](./12-financial-street-forum-2026-rates-bonds-dividends.md)、[04 O节](./04-risk-monitoring.md) |
| 2026-10-20 | 《周期真实义》八篇按阅读顺序归档（当时跨篇框架另在06；2026-10-28已按来源归并至06a） | [06a 逐章与跨篇框架](./06a-cycle-true-meaning-chapter-notes.md) |
| 2026-10-20 | 《大国大城》专题与主权债务制度辨析启动 | [11 专题](./11-spatial-economics-regional-imbalances-and-sovereign-debt.md) |
| 2026-10-19 | 五道口论坛17位已讨论嘉宾完成逐人复盘和横向综合 | [07 第3、9节](./07-wudaokou-2026-policy-cycle-notes.md) |
| 2026-10-18 | 技术革命商业化、股市价格与AI阶段复核（原10并入02） | [02 第2、7节](./02-ai-development-cycle.md)、[05 判断31](./05-current-theses.md) |
| 2026-10-08 | 跨产业比较并入02；公司战略争论只保留05历史版本 | [02 第8节](./02-ai-development-cycle.md)、[05 判断23—25](./05-current-theses.md) |
| 2026-10-08 | AI股债、间接杠杆、表外责任与监测 | [02 第6节](./02-ai-development-cycle.md)、[04 N节](./04-risk-monitoring.md) |

各文件内容归属及更新规范以 [AGENTS.md](./AGENTS.md) 为准；README只提供导航，不重复论文式研究结论。

## 总体投资路径

基础设施驱动型技术革命**可能**经历“技术突破 → 资本扩张 → 商业模式试错 → 投资回报分化 → 产能调整 → 新应用成熟”；阶段可重叠、倒序或不发生出清，不能据此推算交易时点。

AI应用、跨技术革命商业化、CapEx、估值和信用统一见 [02](./02-ai-development-cycle.md)；风险监测见 [04](./04-risk-monitoring.md)，阶段性判断见 [05](./05-current-theses.md)，投资纪律见 [01](./01-investment-philosophy.md)。

## 使用原则

本知识库区分四种内容：

- **事实**：可验证的财务、宏观、行业数据。
- **推论**：由事实推导出的判断。
- **假设**：尚未验证、需要持续观察的观点。
- **规则**：经过讨论后形成的投资纪律。

任何重要观点以后都应标注日期，并保留旧版本，避免用事后信息覆盖当时判断。
