# 价格行为系统学习 V3.1（掌握证据制）

> 2026-12-01：本目录是 Investment-Research-Knowledge-Base 的价格行为学习模块，是课程、知识卡和学习状态的活跃位置。运行下文校验和检索命令前进入 `learning/price-action`。旧项目的归档分支与历史仍由原仓库备份，不是统一仓库的默认学习入口。

> **双用途：** 默认按[专题研究式学习原则](https://github.com/xqc2098948451-byte/Investment-Research-Knowledge-Base/blob/main/system/applied-market-learning.md#学习原则)进行市场研究、查知识和复盘；明确选择正式训练时按三级课程建立价格行为能力。其他流派只作为说明过边界的对照或选修，不能与课程主线混用。

## 先选择你要做的事

| 我现在需要 | 直接入口 | 用途 |
|---|---|---|
| **实践中遇到问题、想查知识** | **[知识库入口](knowledge/README.md)** → [36类问题定位](knowledge/PROBLEM_INDEX.md) | 从症状找到操作指南、原理、误区与相关知识点 |
| 想直接找术语或课程知识点 | [术语别名索引](knowledge/GLOSSARY.md) · [74知识点索引](knowledge/INDEX.md) | 无需按授课顺序翻阅，跨级可查 |
| 想复盘已发生的真实行情 | [案例索引与模板](knowledge/cases/README.md) | 记录当时可见事实、错误判断和事后修正 |
| **正式继续学习或考核** | [课程大纲](CURRICULUM.md) · [考核规则](ASSESSMENT_STANDARD.md) | 依据正式证据维护学习进度 |

**查知识 ≠ 课程考试。** 查询不会自动修改 [LEARNING_STATE.json](LEARNING_STATE.json)；知识卡现为`reference_draft`，原著逐点核验、真实市场案例尚未完成。

## 当前事实
- V3.1 沿用V3.0的**教学体系**并升级考核制度，不是学习成绩重置。当前有效进度始终以 [LEARNING_STATE.json](LEARNING_STATE.json) 为准。开放理论研究不等于正式课程掌握；当前开放研究覆盖见[第一轮研究总结](https://github.com/xqc2098948451-byte/Investment-Research-Knowledge-Base/blob/main/system/market-price-behavior.md#价格行为第一轮研究总结)。
- 保留 **L1/L2/L3、18 模块、74 个知识点及既有知识点 ID**，避免旧链接和后续教学断点失效。
- 每级流程：全点无提示+延迟迁移掌握认证 → 六模块整合检查 → 整级能力诊断 → 按情境覆盖的逐K巩固 → 两段不同背景独立验收 → 晋级。旧80/85分制、84/168/252根硬指标已废止。
- 旧课程历史保留于 `archive/pre-v2-teaching-2026-10-28` 分支及 Git 历史；已见过的历史行情不可冒充全新盲测素材。

## 从哪里开始
1. **认识体系：** [课程架构](docs/COURSE_ARCHITECTURE.md) → [流派与方法边界](docs/TECHNICAL_ANALYSIS_MAP.md)。
2. **检查学习范围：** [三级课程大纲](CURRICULUM.md)；每个知识点的实用教案位于 [L1](lessons/L1_TEACHING_CARDS.md) / [L2](lessons/L2_TEACHING_CARDS.md) / [L3](lessons/L3_TEACHING_CARDS.md)。
3. **检查证据：** [来源规则](SOURCE_POLICY.md)；[观察与验证准则](docs/RESEARCH_VALIDATION.md)。
4. **实际授课：** [教学协议](TEACHING_PROTOCOL.md)、[自适应教学](ADAPTIVE_TEACHING_METHOD.md)。
5. **考核与行情：** [掌握证据制考核](ASSESSMENT_STANDARD.md)、[综合诊断蓝图](EXAM_BLUEPRINT.md)、[数据封闭协议](CASE_DATA_PROTOCOL.md)。
6. **为什么这样改：** [学习研究依据](docs/ASSESSMENT_DESIGN_BASIS.md)、[证据记录格式](docs/ASSESSMENT_RECORD_SCHEMA.md)。

## 教材完备度与维护
- [教材成熟度/逐课发布检查](docs/CONTENT_READINESS.md)：区分已完成的授课提纲与尚未核验的内容。
- [版本变更历史](CHANGELOG.md)：记录V2→V3迁移与保留的标准。
- [仓库结构校验脚本](scripts/validate_repository.py)：本地运行 `python scripts/validate_repository.py` 检查74个ID、进度和站内链接。

## 给 GPT 的双模式入口
- [知识查询流程](knowledge/HOW_TO_USE.md)：遇到问题先查询症状索引、术语及知识卡，不自动授课、考试或写学习成绩。
- **直接描述现实困惑即可查询：** 例如“这根4小时K线越过前高又收回，我当时能确认什么？请按知识库给简短答案、缺失信息、常见误区和精确资料路径；暂不开始课程或考核。” GPT 应先回答问题，再按需打开最相关的1–3张知识卡，不要求先记住课程ID。
- [知识库维护规则](knowledge/MAINTENANCE.md)：未来发现原有解释不足、真实复盘有价值时，按来源与时间边界渐进补充。
- **本地关键词检索（可选）：** 克隆仓库后执行 `python scripts/search_knowledge.py "突破后又收回"`，会显示问题排错指南和对应知识点；也可直接在GitHub浏览 [问题索引](knowledge/PROBLEM_INDEX.md) 而无需运行代码。

## 给 GPT 的强制入口
[AGENTS.md](AGENTS.md) → [GPT_CONTEXT_MAP.md](GPT_CONTEXT_MAP.md) → [LEARNING_STATE.json](LEARNING_STATE.json) → 根据本轮意图读取对应材料。不要把归档分支当作当前课程；不自动开课或揭示未来K线。

## 教材与数据成熟度
- **可用：** 三级课程范围、逐点差异化教学卡（目标／任务／误区）、新版掌握证据考核与数据隔离制度；知识库已具备74张初始概念卡、36条问题路由、10份排错指南。
- **仍需完善：** 74张概念卡的逐点原著正文核验、完整教师讲义、正式教学/考核所需的隔离历史样本、学员真实复盘记录、案例图和正式保密试卷。知识库现有[一份公开历史行情教学复盘](knowledge/cases/CASE-20240111-001.md)，不得用于正式盲测。
- 课程完成、模拟交易结果或历史案例的事后解释，**都不能证明存在可交易的统计优势，也不构成实盘授权**。

**设计原则：** 主线稳定、知识来源透明、不同流派不偷换概念；事实、解释、假设、检验结果永远分开。
