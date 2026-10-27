# 投资框架与 AI 产业周期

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

核心公式：

```
长期方向正确 ≠ 当前价格正确
技术革命真实 ≠ 资产价格合理
泡沫 ≈ 时间错配 + 价格错配 + 融资错配
系统性危机 ≈ 泡沫 + 杠杆 + 期限错配 + 流动性错配
周期不是日历：历史提供机制，不提供固定时点 + 强制清算
```

## 文件索引

- [01-investment-philosophy.md](./01-investment-philosophy.md)：投资哲学、风险与生存纪律
- [02-ai-development-cycle.md](./02-ai-development-cycle.md)：**AI及技术革命合并专题**，涵盖AI技术与应用、互联网和其他产业比较、商业化、CapEx、估值、融资、信用风险及阶段证据
- [04-risk-monitoring.md](./04-risk-monitoring.md)：监测指标与信用压力测试
- [05-current-theses.md](./05-current-theses.md)：带日期的研究判断、竞争性假设与可证伪条件
- [06-macro-cycle-framework.md](./06-macro-cycle-framework.md)：宏观周期与工业化机制
- [06a-cycle-true-meaning-chapter-notes.md](./06a-cycle-true-meaning-chapter-notes.md)：《周期真实义》八篇逐章复盘
- [07-wudaokou-2026-policy-cycle-notes.md](./07-wudaokou-2026-policy-cycle-notes.md)：五道口论坛逐人讨论及综合总结
- [11-spatial-economics-regional-imbalances-and-sovereign-debt.md](./11-spatial-economics-regional-imbalances-and-sovereign-debt.md)：《大国大城》陪读与主权债务讨论
- [12-financial-street-forum-2026-rates-bonds-dividends.md](./12-financial-street-forum-2026-rates-bonds-dividends.md)：金融街论坛、国债与低波红利
- [AGENTS.md](./AGENTS.md)：维护规则及研究分工

**2026-10-27结构调整**：原03、08、10内容并入02；原09 OpenAI战略专项按要求删除，不将其内容整体迁移。原有提交仍可通过Git历史追溯；04继续维护监测口径，05保留日期判断。

## 研究更新索引

本表仅保留研究的更新日期、动作与原文入口。专题证据、反例、适用边界和待验证问题以对应正文为准，不在 README 复述。

| 日期 | 更新内容 | 研究入口 |
| --- | --- | --- |
| 2026-10-27 | 合并AI技术、跨产业生命周期、历史技术革命、CapEx与信用研究；删除09 | [02 合并专题](./02-ai-development-cycle.md) |
| 2026-10-27 | 清理跨文档重复机制、重复监测清单及专题前置摘要；保留历史判断和逐章笔记 | [去重维护规则](./AGENTS.md)、[07](./07-wudaokou-2026-policy-cycle-notes.md)、[11](./11-spatial-economics-regional-imbalances-and-sovereign-debt.md) |
| 2026-10-27 | 《大国大城》第五章：大城市就业包容性与扩张治理 | [11 第13节](./11-spatial-economics-regional-imbalances-and-sovereign-debt.md) |
| 2026-10-26 | 金融街论坛：政策利率、国债与红利资产机制 | [12 专题](./12-financial-street-forum-2026-rates-bonds-dividends.md)、[04 O节](./04-risk-monitoring.md) |
| 2026-10-20 | 《周期真实义》已读八篇按阅读顺序归档；通用周期机制独立维护 | [06a 逐章](./06a-cycle-true-meaning-chapter-notes.md)、[06 框架](./06-macro-cycle-framework.md) |
| 2026-10-20 | 《大国大城》专题与主权债务制度辨析启动 | [11 专题](./11-spatial-economics-regional-imbalances-and-sovereign-debt.md) |
| 2026-10-19 | 五道口论坛17位已讨论嘉宾完成逐人复盘和横向综合 | [07 第3、9节](./07-wudaokou-2026-policy-cycle-notes.md) |
| 2026-10-18 | 技术革命商业化、股市价格与AI阶段复核（原10并入02） | [02 第2、7节](./02-ai-development-cycle.md)、[05 判断31](./05-current-theses.md) |
| 2026-10-08 | 跨产业比较并入02；公司战略争论只保留05历史版本 | [02 第8节](./02-ai-development-cycle.md)、[05 判断23—25](./05-current-theses.md) |
| 2026-10-08 | AI股债、间接杠杆、表外责任与监测 | [02 第6节](./02-ai-development-cycle.md)、[04 N节](./04-risk-monitoring.md) |

**阅读分工**：01为稳定投资纪律；02统一AI技术、资本与跨技术/产业比较；04管指标和压力测试；05管历史判断；06、06a管宏观框架与逐章笔记；07、11、12保留独立专题。已删除的09不再维护。规则见 [AGENTS.md](./AGENTS.md)。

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
