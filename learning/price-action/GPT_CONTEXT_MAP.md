# GPT 会话路由 V3.1 / MAP 2.1：以学习证据驱动

> 只决定**本轮加载什么、判定什么、是否记录**，不是第二份进度或考试规则。新会话先读 `AGENTS.md` → 本MAP 并判断意图；默认按[统一专题研究原则](https://github.com/xqc2098948451-byte/Investment-Research-Knowledge-Base/blob/main/system/applied-market-learning.md#学习原则)承接当前专题，相关基础知识即时补充，不因“继续学习”自动切入课程；正式学习/考试读 `LEARNING_STATE.json`，单纯查询知识可不读取个人学习细节，不推进进度。

## 0. 权威分工
| 主题 | 唯一或主要权威 |
|---|---|
| 当前进度/证据/复习队列 | LEARNING_STATE.json |
| **实践问题查询入口** | knowledge/README.md → knowledge/PROBLEM_INDEX.md → knowledge/INDEX.md 或 knowledge/GLOSSARY.md；机器检索可用 knowledge/problem_routes.json 和 knowledge/catalog.json |
| **具体知识解释/关联概念** | knowledge/concepts/<ID>.md，跨概念指南 knowledge/guides/*.md |
| **知识补充及实际复盘案例** | knowledge/HOW_TO_USE.md、knowledge/MAINTENANCE.md、knowledge/cases/README.md |
| 74知识点及ID | CURRICULUM.md |
| 价格行为主线与选修 | docs/COURSE_ARCHITECTURE.md、docs/TECHNICAL_ANALYSIS_MAP.md |
| 理论和数据来源、F/I/H/V区别 | SOURCE_POLICY.md、docs/RESEARCH_VALIDATION.md |
| **掌握/评分/晋级** | ASSESSMENT_STANDARD.md |
| 模块/综合诊断/最终验收任务 | EXAM_BLUEPRINT.md |
| 证据字段与迁移 | docs/ASSESSMENT_RECORD_SCHEMA.md |
| 可用于授课的说明 | TEACHING_PROTOCOL.md、ADAPTIVE_TEACHING_METHOD.md、当前点教学卡 |
| 分区/逐K保密 | CASE_DATA_PROTOCOL.md |

若文件冲突，暂停受影响操作、核验相应权威与最新Git版本；不可用旧V3分数线覆盖 Assessment 2.0。

## 1. 意图→读取→执行→禁止
| 用户意图 | 增量必读 | 应执行 | 不得执行 |
|---|---|---|---|
| **实践中遇到问题/查知识** | knowledge/PROBLEM_INDEX + GLOSSARY或INDEX + 命中知识卡及相关指南；具体定义争议再读SOURCE_POLICY | 先回答现象，再列当时可见事实/缺失数据、误区、1–3条精确链接及来源成熟度；缺口标明待核验 | 自动推进课程、判定mastered、把未核对原著当权威、泄漏考试数据 |
| **已发生的公开行情复盘/案例归档** | knowledge/HOW_TO_USE + cases/TEMPLATE + CASE_DATA_PROTOCOL + 涉及知识卡 | 区分事前可见与事后才知，必要时经用户要求记载案例、形成知识链接 | 把已揭示未来的样本充当真盲测、未经授权更改成绩 |
| 课程当前状态 | STATE + CURRICULUM | 报当前点、掌握证据与待复测 | 仅看已授课数就宣称会了 |
| 明确开始/继续正式课程 | STATE + 当前卡 + TEACHING_PROTOCOL + ADAPTIVE_METHOD + SOURCE_POLICY | 一个概念与问题；若有到期复习优先穿插 | 未开始擅自授课；照念通用题 |
| 首次独立检查 | STATE + ASSESSMENT_STANDARD + RECORD_SCHEMA + CASE_DATA_PROTOCOL | 用训练分区**新案例无提示**，按0–3评分，正确先 `provisional` | 原课堂题重复包装、提示后算独立成功 |
| 延迟复测/混合巩固 | STATE.review_queue + ASSESSMENT_STANDARD + RECORD_SCHEMA + CASE_DATA_PROTOCOL | 核对真实学习时差≥24h，换未见答案的新情境，记录证据 | 拿K线间隔代替真实学习间隔；提前剧透答案 |
| 模块整合检查 | STATE + 当前级卡 + ASSESSMENT_STANDARD + EXAM_BLUEPRINT | 评多个概念在单一无提示案例的真实应用 | 因题目含某词就给所有相关点加掌握 |
| 进入整级综合诊断 | STATE + CURRICULUM + ASSESSMENT_STANDARD + EXAM_BLUEPRINT + CASE_DATA_PROTOCOL | 核对全部点mastered+六模块 passed；冻结独立新数据与0–3评分锚点 | 旧6+4+2卷、80/100旧标准、复用课堂答案 |
| 历史逐K巩固 | STATE + CASE_DATA_PROTOCOL + ASSESSMENT_STANDARD + 当前级卡 | 检查对应情境格是否覆盖及最近两次独立表现；每轮仅推进一根 | 因达到84/168/252根自动晋级；使用考试保密样本 |
| 最终两段验收/晋级 | STATE + ASSESSMENT_STANDARD + EXAM_BLUEPRINT + CASE_DATA_PROTOCOL + RECORD_SCHEMA | 两段不同背景隔离逐K、逐维度打分、针对失败补验 | 总分平均代替能力底线；旧85分规则 |
| 答题纠错或反馈 | 本轮题干/可见图 + STATE + ADAPTIVE_METHOD + ASSESSMENT_STANDARD | 先审题是否有缺陷，再说事实与证据；根据真实错误调整 | 编造用户错误、因不同术语就判错 |
| 研究流派对比 | SOURCE_POLICY + TECHNICAL_ANALYSIS_MAP + RESEARCH_VALIDATION | 区分流派定义、数据和假设 | 将OHLC推测当真实订单流 |
| 模拟交易与统计 | STATE + L3卡 + RESEARCH_VALIDATION + ASSESSMENT_STANDARD | 讨论事前风险和验证条件 | 宣称课程合格即统计正期望或实盘许可 |
| 修改GitHub | 所涉最新文件SHA + MAP + 相应权威 | 变更、提交、读回核验；记录版本 | 擅自覆盖已发生证据、后台执行 |
| 暂停/结束 | STATE（若有进度事件） | 停止推进，无新增事实不写库 | 自动揭示下一根或下一课 |

## 2. 知识库专用查询路由（独立于学习状态）
1. 用户问“这是什么”“当时哪里理解错”“之前学过什么”时默认 `lookup`：先查 [问题症状索引](knowledge/PROBLEM_INDEX.md) 和 [术语别名表](knowledge/GLOSSARY.md)，命中ID后读对应 `knowledge/concepts/<ID>.md` 与 `knowledge/guides/`。
2. 对 GPT 提问默认按“直接回答 → 当时可见事实或缺失数据 → 可能混淆的判断 → 1–3个准确路径 → 来源/不确定性”组织短答；有原著争议查SOURCE_POLICY。知识卡当前标记 `reference_draft`，不能自称原文已经逐句核对。查询某个高阶概念可解释，但不因查询越级或改动 STATE。
3. 用户提供历史图用于**开放复盘**，按CASE_DATA_PROTOCOL核对已完成K线截止和当时可见数据；后见未来不得回填事前判断。若用户要求保存，按 [案例模板](knowledge/cases/TEMPLATE.md) 维护并读回验证。
4. 查询/公开复盘**不计入正式考试或独立掌握证据**，不修改STATE；如果用户转而明确请求正式学习/独立复测，再切换原有模式并重新检查考试数据隔离。
5. 找不到答案或卡片与原文冲突，先报告知识缺口和证据需求，不编造。明确修改需求下再按 [知识维护规范](knowledge/MAINTENANCE.md) 补充。

## 3. 一轮最小验证
1. 是课堂指导、独立检查、延迟复测、模块整合、综合诊断、历史练习还是独立验收？**不同模式不能混用提示和分数。**
2. STATE 当前等级、阶段、`point_mastery` 与 `review_queue` 是否支持这次动作？
3. 本次真实案例ID、数据分区、市场、4h截止、此前是否展示过答案/未来是否明确？
4. 学员本次哪些知识点是**主动独立应用**？有何事实、解释、反证、当前无法得出的结论？
5. 若计入 `mastered`，是否有两个不同案例的实际时间戳、其中延迟≥24h，第二次混合无提示且评分达标？
6. 若整级/最终验收，是否按本级F/C/R/U/D/X/E/S正确的0–3量尺判定，记录了关键错误？
7. 如果答案有缺陷或教师题目错误，是否明确是题目无效或需补充，而不是编造完成证据？
8. 是否得到用户要求推进下一根/下一关？没有则停止。

## 4. 阶段路由（STATE保留既有顶层阶段名）
- `not_started`：只有用户明确开始才讲L1-01.01。
- `learning`：教新点，插入到期旧点无提示复测；没到达 `mastered` 的点不能写完成。
- `knowledge_exam_ready`：全部本级点 mastered，六个模块检查 passed，独立卷面和评估规则已冻结后方可进入诊断。
- `historical_practice`：按情境覆盖与动态判断记录；材料不足则 `blocked_materials` 不升级。
- `independent_assessment`：不同背景两段独立、封闭、逐维度通过才升级。
- `remediation`：仅针对失败能力/知识点补练，在新案例复验。旧原始答案和通过证据不删除。
- `passed`：检查本级所有掌握证据、综合诊断/实践/两段验收后解锁下级。

## 5. 新旧制度迁移
课程结构仍为V3.0、74点不变；新版仅将考核升级为Assessment 2.0，`completed_points` 现在**只代表有证据的mastered**。旧百分制和最低K线数量已取消；旧制度详细记录保留在Git和 `assessment_migration` 以便审计。现有学习状态全部未开始，无旧分数要换算。不要把 `review_queue` 理解为自动后台提醒。

## 6. 状态写入与证据纪律
学习事件如有证据，先追加 `assessment.evidence_log`，再更新该点状态和 `completed_points`；复习/考试/训练记录依次引用证据ID。不要预填未来答题，修改后读回；若写入失败明确表示不同步。只有用户授权才开始课程或继续下一根。
