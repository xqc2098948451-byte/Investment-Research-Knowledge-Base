# 学习与市场应用

这里是完整的金融课程、价格行为课程与知识检索入口。与 [通用理论](../system/README.md)、[独立研究](../research/README.md)、[书籍陪读](../reading/README.md) 共用同一个仓库。默认[专题研究式学习](../system/applied-market-learning.md#学习原则)：以有金融基础的投资研究者为对象，必要基础知识在专题内即时补充，跨层级检索无需通关。正式课程仅在明确选择时使用，不为了课程完成率重复学习。

## 先选择当前问题

承接当前专题，不按课程编号机械拆课。按[宏观、微观、交易策略三层架构](../system/integrated-economic-and-investment-framework.md#投资研究三层架构)调用知识。研究问题需要计算时，优先使用[计算工具库](../tools/README.md)；理解方法、输入、结果和假设即可，不要求用户手算，也不因工具输出自动通过课程。

| 当前需要 | 直接入口 |
| --- | --- |
| 结合实际市场学习一个问题 | [市场应用学习](../system/applied-market-learning.md) · [核心资产公开案例](../research/asset-markets/2022-06-cross-market-price-behavior.md) |
| 查交易规则、累计仓位、杠杆或策略评价 | [交易方法与策略检验](../system/trading-strategy-methods.md) · [计算工具](../tools/README.md) |
| 查金融工具、经济学、估值、统计或风险 | [金融知识检索](./finance/08-知识检索/README.md) · [金融与经济基础速查](../system/financial-knowledge-and-tools.md) |
| 查K线、趋势、突破、回踩等技术分析问题 | [价格行为问题索引](./price-action/knowledge/PROBLEM_INDEX.md) · [技术分析速查](../system/market-price-behavior.md) |
| 明确选择正式金融课程 | [金融课程](./finance/README.md) · [教学入口](./finance/GPT_START_HERE.md) |
| 明确选择正式价格行为课程或独立考核 | [价格行为课程](./price-action/README.md) · [三级课程大纲](./price-action/CURRICULUM.md) |
| 研究真实资产的定价、历史或当前市场 | [金融资产研究](../research/asset-markets/README.md) |
| 书籍原文与陪读 | [阅读目录](../reading/README.md) |

## 两套课程在同一个知识体系内

### 金融与经济

- [L1 基础知识](./finance/01-基础知识-L1/README.md)：八模块、36个知识点；实际授课可参考23个组合单元。
- [L2 分析方法](./finance/02-分析方法-L2/README.md)：45个默认教学单元，连接宏观、微观、实证、金融工具、定价、组合、风险及检验。
- [L3 综合应用](./finance/03-综合应用-L3/README.md)：八模块的实践任务。
- [金融事件案例](./finance/04-案例研究/金融事件/README.md) · [金融数学与模型](./finance/05-金融数学与模型/README.md) · [来源与检索](./finance/08-知识检索/README.md)。

### 价格行为与技术分析

- [三级大纲](./price-action/CURRICULUM.md)：L1观察事实、L2理解结构与背景、L3模拟决策和检验，共18模块、74点。
- [74个知识点](./price-action/knowledge/INDEX.md) · [术语](./price-action/knowledge/GLOSSARY.md) · [36类实践问题](./price-action/knowledge/PROBLEM_INDEX.md) · [排错指南](./price-action/knowledge/guides/README.md)。
- [历史案例](./price-action/knowledge/cases/README.md) · [数据隔离协议](./price-action/CASE_DATA_PROTOCOL.md) · [证据和检验](./price-action/docs/RESEARCH_VALIDATION.md)。

知识卡、课程规划和来源目录并不代表完整教材、已经逐项核验或用户已经掌握。按问题查询时，可跨课程和层级阅读，不自动修改正式学习状态。

## 边学边用

从专题或市场问题入手，例如研究标普500盈利与估值变化时，一起讲指数机制、盈利、现金流、折现率、估值及风险溢价，按需调用价格行为和宏观证据。相关知识直接讲清，不另排基础课；保留竞争解释与反证，无需机械完成一套流程。

同一知识只维护一个主文：基础课程与知识卡的原定义、详细教学和练习归学习目录；通用跨领域提炼和应用接口归 system；真实市场、经济与历史案例研究归 research；原书论证及实际读书进度归 reading。速查正文不重复扩写整套课程。

## 正式进度与资料维护

正式课程是可选的系统训练路径，不是日常市场应用的前置条件。用户明确选择正式授课或考核时，才按课程原有标准执行。进度只有两份各自唯一的有效记录：

- [金融学习进度](./finance/PROGRESS.md)，内容成熟度另见 [CONTENT_STATUS](./finance/CONTENT_STATUS.md)。
- [价格行为学习状态](./price-action/LEARNING_STATE.json)，考核依据 [ASSESSMENT_STANDARD](./price-action/ASSESSMENT_STANDARD.md)。

原记录完整保留，不能因知识查询、市场分析、迁移或CI校验自动推进进度。项目指令、市场数据和个人账户仍遵守各自权限边界。

<details>
<summary>迁移来源与技术维护</summary>

2026-12-01 完整迁入两个原私有仓库的 main 快照。原始文件迁入提交为 `6de370579853375ae97f304ac6244219c4967621`。140份金融文件来自 `8d005885cc0cd09d5c00fcc58ae3db3349093ba0`；124份价格行为文件来自 `f5f11f648f6aa4867a78b8e899828fc073d8ae4c`；快照逐文件核对 Git blob SHA 和文件模式一致。原仓库及归档分支保留历史备份，未在此次迁移中删除或改写；完整历史提交链未迁入。此后本仓库的 learning 目录是活跃维护入口，不需要在旧仓库重复更新。

两套课程内部相对路径、编号及原校验脚本保持原结构；原嵌套 GitHub Actions 文件用于保存来源配置，实际触发由[根目录工作流](../.github/workflows/validate-learning.yml)负责。手动运行时分别进入 `learning/finance` 或 `learning/price-action`，按各自 README 执行。

</details>

[仓库首页](../README.md) · [维护规则](../AGENTS.md)
