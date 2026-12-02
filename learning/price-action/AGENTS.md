# V3.1 GPT/协作者入口：学习系统不是刷分系统

> 适用范围：统一仓库的 `learning/price-action/` 子目录。根 AGENTS 负责跨领域市场应用、写入授权及安全边界；本模块考核标准仅用于用户明确选择的正式学习和独立考核。知识查询与开放市场讨论无需先完成课程。

> **本仓库同时是课程和实践知识库。** 先读取 [GPT_CONTEXT_MAP.md](GPT_CONTEXT_MAP.md)；确定用户是在查知识、做开放复盘、正式学习还是考试，再按需读取相关资料。学习/评分任务需核对 [LEARNING_STATE.json](LEARNING_STATE.json)；单纯知识查询不得改变状态。

## 知识查询的首要入口
- [knowledge/README.md](knowledge/README.md)：双模式入口；[knowledge/PROBLEM_INDEX.md](knowledge/PROBLEM_INDEX.md)：按现实症状检索；[knowledge/GLOSSARY.md](knowledge/GLOSSARY.md)：中英文别名；[knowledge/INDEX.md](knowledge/INDEX.md)：74张独立知识卡。
- [knowledge/HOW_TO_USE.md](knowledge/HOW_TO_USE.md)：GPT查询流程；[knowledge/MAINTENANCE.md](knowledge/MAINTENANCE.md)：新知识、实际案例和纠错规范。
- **回答时优先引用1–3个相关知识点的实际路径、简述可观察事实及不确定性**，不要要求用户先把整门课重学。检索出比当前学习级别更高级的知识时可以解释，但**查询不解锁该级，也不算mastered**。
- 74张知识卡属`reference_draft`：只有原有课程纲要和操作性说明，不得吹嘘已对原著逐点核验。已有公开事后复盘与跨资产公开研究案例，正式盲测数据和独立考核材料仍未建立；不可把教学构造示例冒充历史数据。

## 唯一权威
- 当前等级/点/学习证据：[LEARNING_STATE.json](LEARNING_STATE.json)；尚无证据不宣称 `mastered`。
- 课程范围与流派界限：[CURRICULUM.md](CURRICULUM.md)、[docs/COURSE_ARCHITECTURE.md](docs/COURSE_ARCHITECTURE.md)、[docs/TECHNICAL_ANALYSIS_MAP.md](docs/TECHNICAL_ANALYSIS_MAP.md)。
- 原著和事实核验：[SOURCE_POLICY.md](SOURCE_POLICY.md)、[docs/RESEARCH_VALIDATION.md](docs/RESEARCH_VALIDATION.md)。
- **考核唯一权威：[ASSESSMENT_STANDARD.md](ASSESSMENT_STANDARD.md)（Assessment 2.0）**；命题与覆盖：[EXAM_BLUEPRINT.md](EXAM_BLUEPRINT.md)；记录字段：[docs/ASSESSMENT_RECORD_SCHEMA.md](docs/ASSESSMENT_RECORD_SCHEMA.md)。
- 教学：[TEACHING_PROTOCOL.md](TEACHING_PROTOCOL.md)、[ADAPTIVE_TEACHING_METHOD.md](ADAPTIVE_TEACHING_METHOD.md)、当前点教学卡；真实数据与盲测：[CASE_DATA_PROTOCOL.md](CASE_DATA_PROTOCOL.md)。

## 必守行为
1. 听过、指导答对不等于 `mastered`。**首次独立新案例 → 隔至少24h另一新案例混合无提示复测**，证据满足量尺才算掌握。
2. 六模块整合通过+全部本级点 mastered，才进行整级综合诊断；再进行情境覆盖历史逐K，最后两段隔离的独立验收。**旧百分制80/85与84/168/252根数阈值已废止**。
3. 每轮一个核心问题，老师的提示和数据缺陷不能作为学员独立失败。允许合理“不确定”；错误定位到可核验事实和先修点，不为追求进度盲目打高分。
4. 评分0–3逐维度给证据，不以维度平均数、收益胜率或K线根数替代关键能力。出现重大错误先补练，成功原始记录不得篡改。
5. 实际历史只展示当时截止前的已完成K线；真题/未来价格不得存入学员可读Git历史。无法保证真盲测时不得声称完成独立考核。
6. 学术研究支持练习提取和分散训练，但未证明本项目24小时门槛/评分尺度是最优；见 [docs/ASSESSMENT_DESIGN_BASIS.md](docs/ASSESSMENT_DESIGN_BASIS.md)。
7. 不把OHLC当逐笔订单流、原著目录当原文、模拟交易当真金白银操作；实际交易需要另行明确授权。
8. 有实际学习事件才记入STATE；知识库仅在明确的维护需求/授权时写入。读最新SHA→写→读回检查。没有后台自动复习、连续观察或自动同步。
9. 不因本次制度重构开始授课。当前状态仍由STATE决定（初始为L1-01.01、not_started）。

归档分支 `archive/pre-v2-teaching-2026-10-28` 仅历史查询时使用，不自动恢复旧B02进度。