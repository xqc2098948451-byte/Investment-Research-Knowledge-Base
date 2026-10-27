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

- [01-investment-philosophy.md](./01-investment-philosophy.md)：完整投资哲学与风险原则
- [02-ai-development-cycle.md](./02-ai-development-cycle.md)：AI 与互联网革命的阶段对比
- [03-ai-financial-cycle.md](./03-ai-financial-cycle.md)：AI 从技术革命到信用周期的演化
- [04-risk-monitoring.md](./04-risk-monitoring.md)：需要长期跟踪的领先指标
- [05-current-theses.md](./05-current-theses.md)：当前阶段性判断与待验证假设
- [06-macro-cycle-framework.md](./06-macro-cycle-framework.md)：工业化、资本、库存、金融与全球周期的通用分析框架
- [06a-cycle-true-meaning-chapter-notes.md](./06a-cycle-true-meaning-chapter-notes.md)：《周期真实义》已读八篇逐章复盘、历史局限与机制修正
- [07-wudaokou-2026-policy-cycle-notes.md](./07-wudaokou-2026-policy-cycle-notes.md)：2026 五道口首席经济学家论坛逐人讨论、宏观信用闭环、阶段性判断与待验证问题
- [08-industry-innovation-lifecycles.md](./08-industry-innovation-lifecycles.md)：互联网、AI、新能源汽车、医药、航空航天的产业生命周期与投资分析
- [09-openai-vertical-focus-and-ecosystem.md](./09-openai-vertical-focus-and-ecosystem.md)：OpenAI 纵向研发优先、通用平台和“卫星城市”合作生态的战略争论
- [10-technological-revolutions-commercialization-and-equities.md](./10-technological-revolutions-commercialization-and-equities.md)：工业革命以来的技术盈利初期、五阶段商业化、股市定价错位及2026年AI投资扩张期判断
- [11-spatial-economics-regional-imbalances-and-sovereign-debt.md](./11-spatial-economics-regional-imbalances-and-sovereign-debt.md)：《大国大城》陪读：空间集聚、区域均衡、土地指标、欧元区类比、货币主权及债务风险边界
- [12-financial-street-forum-2026-rates-bonds-dividends.md](./12-financial-street-forum-2026-rates-bonds-dividends.md)：2026金融街论坛、隔夜利率走廊、SLF/BNSF、国债收益率及低波红利研究
- [AGENTS.md](./AGENTS.md)：以后由 Codex/GPT 维护本目录时遵循的规则


## 研究更新索引

本表仅保留研究的更新日期、动作与原文入口。专题证据、反例、适用边界和待验证问题以对应正文为准，不在 README 复述。

| 日期 | 更新内容 | 研究入口 |
| --- | --- | --- |
| 2026-10-27 | 清理跨文档重复机制、重复监测清单及专题前置摘要；保留历史判断和逐章笔记 | [01—06](./01-investment-philosophy.md)、[07](./07-wudaokou-2026-policy-cycle-notes.md)、[11](./11-spatial-economics-regional-imbalances-and-sovereign-debt.md) |
| 2026-10-27 | 《大国大城》第五章：大城市就业包容性与扩张治理 | [11 第13节](./11-spatial-economics-regional-imbalances-and-sovereign-debt.md) |
| 2026-10-26 | 金融街论坛：政策利率、国债与红利资产机制 | [12 专题](./12-financial-street-forum-2026-rates-bonds-dividends.md)、[04 O节](./04-risk-monitoring.md) |
| 2026-10-20 | 《周期真实义》已读八篇按阅读顺序归档；通用周期机制独立维护 | [06a 逐章](./06a-cycle-true-meaning-chapter-notes.md)、[06 框架](./06-macro-cycle-framework.md) |
| 2026-10-20 | 《大国大城》专题与主权债务制度辨析启动 | [11 专题](./11-spatial-economics-regional-imbalances-and-sovereign-debt.md) |
| 2026-10-19 | 五道口论坛17位已讨论嘉宾完成逐人复盘和横向综合 | [07 第3、9节](./07-wudaokou-2026-policy-cycle-notes.md) |
| 2026-10-18 | 技术革命商业化、股票估值不同步及AI阶段复核 | [10 专题](./10-technological-revolutions-commercialization-and-equities.md)、[05 判断31](./05-current-theses.md) |
| 2026-10-08 | 跨产业生命周期、OpenAI纵横战略的竞争性假设 | [08](./08-industry-innovation-lifecycles.md)、[09](./09-openai-vertical-focus-and-ecosystem.md) |
| 2026-10-08 | 股权、债务、间接杠杆、表外责任和D1/D2/D3指标 | [03 第16—18节](./03-ai-financial-cycle.md)、[04 N节](./04-risk-monitoring.md) |

**阅读分工**：01 为稳定投资纪律；02 为 AI 技术与应用；03 为 AI 资本开支及信用传导；04 为统一指标和压力测试；05 只记录带日期的判断快照；06 为可迁移宏观机制，06a 为《周期真实义》逐篇笔记；07、11、12 保留各自来源和具体情境；08—10 分别讨论产业组织、企业战略和跨技术革命的商业化历史。维护细则见 [AGENTS.md](./AGENTS.md)。


## 总体投资路径

基础设施驱动型技术革命**可能**经历“技术突破 → 资本扩张 → 商业模式试错 → 投资回报分化 → 产能调整 → 新应用成熟”；阶段可重叠、倒序或不发生出清，不能据此推算交易时点。

技术与应用演化见 [02](./02-ai-development-cycle.md)，资本开支和信用约束见 [03](./03-ai-financial-cycle.md)，跨时代商业化与股价错位见 [10](./10-technological-revolutions-commercialization-and-equities.md)。投资者的生存、杠杆与流动性纪律统一见 [01 第5、8—11节](./01-investment-philosophy.md)，不在此复制行动链。

## 使用原则

本知识库区分四种内容：

- **事实**：可验证的财务、宏观、行业数据。
- **推论**：由事实推导出的判断。
- **假设**：尚未验证、需要持续观察的观点。
- **规则**：经过讨论后形成的投资纪律。

任何重要观点以后都应标注日期，并保留旧版本，避免用事后信息覆盖当时判断。
