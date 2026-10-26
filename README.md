# 投资框架与 AI 产业周期

## 独立仓库身份与治理边界

Repository: [xqc2098948451-byte/Investment-Research-Knowledge-Base](https://github.com/xqc2098948451-byte/Investment-Research-Knowledge-Base)

Repository role: `EVOLVING_RESEARCH_KNOWLEDGE_BASE`

本仓库是独立演进的投资研究知识库，不是 `PRODUCT_REQUIREMENTS_AUTHORITY`，也不是 Personal-Asset-Management 的 runtime dependency；该产品的 build / test / deploy 不依赖本仓库实时可访问性。

研究不会自动改变资产配置、风险阈值、策略 defaults、product / business / frontend baseline、Architecture、Implementation Plan 或 WU / DAG。研究结论需要进入产品规则时，必须回到 [Personal-Asset-Management](https://github.com/xqc2098948451-byte/Personal-Asset-Management)，通过明确 Owner decision 及适用 BCR / ACR / IPCR；研究 commit 本身不授予产品变更、实现、部署或自动交易权限。

当前研究资料不构成投资建议，不代表自动交易授权。

迁移来源为 Personal-Asset-Management exact main `a245b102057a3cfed59e8ace6cf2a3772913cb23` 的 `docs/investment-framework/`；使用 `git subtree split` 保留 19 笔相关提交。原始迁移快照 `7d25166d2d59acf8e43c74e7018e5a04b98719fe` 的 12 个文件与源子树逐 blob / SHA-256 完全相同；本后续治理提交仅补充 README 身份及修复 AGENTS 的仓库边界/外部治理链接，研究正文不改。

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

## 2026-10-26｜金融街论坛：国债与低波红利研究

新增 [12金融街论坛政策专题](./12-financial-street-forum-2026-rates-bonds-dividends.md)，整理隔夜政策利率、利率走廊、SLF、BNSF、美国制度参照、国债期限溢价及红利股票估值/银行息差的双向效应；保留主动ETF与融资市争议、可证伪指标及政策生效条件。阶段性假设在05、风险指标在04，均不改变产品或组合规则。

## 2026-10-20｜《周期真实义》按章节复盘

新增 [06a《周期真实义》逐章复盘](./06a-cycle-true-meaning-chapter-notes.md)，将此前分散在 [06通用宏观周期框架](./06-macro-cycle-framework.md) 和陪读讨论中的已读八篇文章，按阅读顺序整理为“原文问题—机制—讨论修正—适用边界—观察指标—一句话复习”。**06继续作为跨篇机制索引，06a作为按篇章复习入口**；不把作者2000年代的策略预测写成当代有效的固定规律，也不改动既有研究及产品基线。

## 2026-10-20｜《大国大城》与主权债务机制陪读

新增 [11空间经济与主权债务专题](./11-spatial-economics-regional-imbalances-and-sovereign-debt.md)：区分经济集聚与居民福利均衡；拆分“中国经济欧元区化”的空间配置、地方财政和货币流动性三种机制；辨析建设用地使用权与指标调剂；比较中等收入陷阱、马尔萨斯陷阱；澄清希腊欧元债、德国黄金马克赔款和信用货币本币债务的适用边界。保留人口迁移与存量地方债务之间的潜在矛盾作为待验证假设。06继续维护通用周期机制，11独立维护空间经济与货币主权，避免重复。

## 2026-10-19｜五道口论坛整体总结

已完成2026年清华五道口首席经济学家论坛17位嘉宾的理论收束，并补充[论坛研究笔记第9节：整场论坛综合总结](./07-wudaokou-2026-policy-cycle-notes.md#9-2026-10-19整届论坛综合总结17位已讨论嘉宾)。该节将增长与财政、债务及信用修复、收入需求与AI、美元体系及人民币国际化归入统一的宏观经济闭环，区分嘉宾主张、研究者判断和待验证命题。研究内容不自动转为投资或产品规则。

## 2026-10-18｜技术革命商业化与股市定价研究

新建 [10技术革命专题](./10-technological-revolutions-commercialization-and-equities.md)：区分效率替代、建设瓶颈、标准控制三种盈利机制，以及技术扩散、CapEx/盈利、股票估值不同步的五阶段框架。对AI作出**基础设施投资扩张期**的阶段性研究判断（不代表AI股票仍在同一上涨阶段）；对应 [05判断31](./05-current-theses.md)。

**知识库去重分工**：02维护AI应用与技术范式；03维护CapEx和信用；04维护风险指标；05维护历史快照与当期判断；06维护宏观周期；08维护不同产业组织差异；10统一历史技术革命与股市比较。已合并02/08重复的AI互联网相似性概述，并将01/06的重叠信用传播原理改为交叉引用；没有删除已有重要判断。

## 2026-10-08｜跨产业研究增量

本轮新增两条研究方向：其一，将**行业增长与股东回报分离**，按产业组织类型比较互联网、AI、汽车、医药和航空航天；其二，将 **OpenAI 的模型研发 vs 平台/行业生态扩张** 作为可证伪的资本配置假说。详见 08 与 09 专题，并已同步更新 02、03、04、05。

## 2026-10-08｜股权、债权与间接杠杆

新增研究：区分**股权估值重置、债权减值和信用收缩**；整理 AI 产业的直接债务、股权融资、SPV 表外责任与股权投资人上层借款；建立 D1/D2/D3 三轴监测。**债务融资的重要性上升不等于全行业已以债权为主**。见 [03](./03-ai-financial-cycle.md) 第16—18节、[04](./04-risk-monitoring.md) N节、[05](./05-current-theses.md) 判断26—30、[06](./06-macro-cycle-framework.md) 第17节。

## 总体投资路径

> 以下描述更偏重基础设施驱动型技术革命的可能风险情景，不是每项技术革命必经的单一路径；商业化可以直接从旧行业降本开始，且不必然发生泡沫破裂。参见 [10](./10-technological-revolutions-commercialization-and-equities.md)。

```
技术突破
→ 资本确认
→ 基础设施短缺
→ 超额利润
→ 大规模 CapEx
→ 估值扩张
→ 金融化
→ 可能的过度投资
→ 出清
→ 成本下降
→ 应用端商业模式成熟
→ 新一轮产业扩张
```

投资者的对应行为：

```
早期承担有限风险
→ 中期持有确定性赢家
→ 后期降低脆弱性
→ 保持流动性
→ 不用高杠杆押注崩盘时间
→ 等待强制出清
→ 在极端错价中购买长期优质资产
```

## 使用原则

本知识库区分四种内容：

- **事实**：可验证的财务、宏观、行业数据。
- **推论**：由事实推导出的判断。
- **假设**：尚未验证、需要持续观察的观点。
- **规则**：经过讨论后形成的投资纪律。

任何重要观点以后都应标注日期，并保留旧版本，避免用事后信息覆盖当时判断。
