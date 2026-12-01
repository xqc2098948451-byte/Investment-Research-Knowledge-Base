# 掌握证据记录协议（Assessment 2.0）

**唯一进度存储：** `LEARNING_STATE.json`。本文件只定义字段语义和如何防止「教师说掌握了但找不到证据」。Git历史保留历次变更；禁止补造记录或事后篡改当时回答。

## 顶层数据
- `schema_version = "3.1"`，`curriculum_version = "3.0"`：课程74个ID保持不变；只升级评估存储结构。
- `assessment_framework_version = "2.0"`：评估规则版本。
- `level_progress.Lx.completed_points`：**仅**收录在 `assessment.point_mastery` 中处于 `mastered` 的点，不能用已讲解代替。
- `level_progress.Lx.knowledge_exam`：仍采用 `not_started/locked/ready/in_progress/passed/needs_remediation/blocked_materials` 等状态；这个字段表示 **整级综合诊断**，不再表示100分卷面考试。
- `level_progress.Lx.historical_practice`：包含 `status`、`bars_observed`（仅描述量，不作通过线）、`covered_scenarios`（见标准情境格）、`training_checks`（证据ID列表）；不再设置 `minimum_bars`。
- `level_progress.Lx.independent_assessment`：完成最后两段不同背景的盲验收才能变 `passed`。
- `assessment.point_mastery`：只为发生过真实学习行为的知识点创建对象，其余隐含 `not_started`。
- `assessment.module_checks`：以模块ID为键，保存 `status`、`evidence_ids`。
- `assessment.review_queue`：待做的延迟/遗忘复测；无后台自动任务。
- `assessment.level_diagnostics`：以等级为键，记录 `status`、`dimension_scores`、`covered_modules`、`evidence_ids`。
- `assessment.assessment_segments`：保留两段验收各自案例ID、情境、分维度评分与复训历史。
- `assessment.evidence_log`：**仅追加**已真实发生且已确认的学习证据，条目须有唯一 `id`，原题引用、时间、数据截止、原判断摘要、**逐知识点评分 `point_scores`** 与反馈。单一案例可记录多个 `point_ids`，但每个点都要有独立的 `point_scores[point_id]`，不可共用一个总分冒充所有点掌握。

## 一次真实评价记录格式（仅供格式示例；不得写入STATE）
```json
{
  "id": "ev-000001",
  "kind": "point",
  "occurred_at_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "case_id": "training-dataset-case-A",
  "partition": "training",
  "as_of_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "point_ids": ["L1-06.02"],
  "unprompted": true,
  "feedback_given_before_response": false,
  "context": "directional",
  "point_scores": { "L1-06.02": 3 },
  "mixed_review": true,
  "dimensions": { "F": 3, "U": 3 },
  "critical_error": false,
  "answer_summary": "简要记录学员真实给出的价格证据和结论（不写未来答案）",
  "scorer_notes": "说明为什么给3，不只填'正确'"
}
```
实际日期、价格和判断未发生时，不写此示例为已完成记录。该示例中 `mixed_review:true` 只适用于确属延迟混合回忆的事件；首次独立检查应填 `false`。

## 从练习到 mastered 的程序规则
1. `learning` → 第一次不同案例**无提示 ≥2级**、无关键错误 → `provisional`；`evidence_ids` 记入第一次事件。
2. 与首次事件实际时间相隔至少24小时，换第二个尚未见过答案的案例，采用混合回忆、无提示且核心表现达到3，其他应评维度≥2、无关键错误 → `mastered`；增加第二事件，加入 `completed_points`。
3. 如后来发现关键理解错误 → 保留旧 `evidence_log`，将本点转成 `review_due`，从当前 `completed_points` 暂移除并加入 `review_queue`；再按标准补证据。**旧成绩仍可审计**。
4. 任一次独立检查如得到提示、重复看过解答或引用未来信息，不得计入独立通过证据。遇题目本身缺陷则记为 `invalid_item`，不归咎学员。
5. 一个事件可以涉及多个知识点，但仅给**被学员明确独立使用的知识点**增加证据。多次复制同一回答、一次案例不同截图不算两个新案例。
6. 由于仓库对学习者可见，**不能将仍保密的正式验收答案或完整未来价格写入 Git**；只存题号/散列、来源与已公开给学员的内容。若无法确保隔离，明确降级为非盲练习。

## 反例（必须拒绝写入）
- 学完 `L1-06.02` 后在原课堂图上答对一次，立即写 `completed_points`；
- 同一根K线换两种截图伪造两份独立证据；
- 只有 `score:3`，没有具体价格事实、观察截止、时间和理由；
- 评完失败后删除旧事件，改写成首次通过；
- GPT为了让进度好看跳过仍在 `review_due` 的核心点。

## 本次 V3.0→V3.1 迁移
- 原学员进度为 L1-01.01、`not_started`、所有 `completed_points: []`，因此`assessment`各日志初始为空；**绝不虚构成功案例**。
- 原历史根数要求与分数线作为版本记录保留于 `assessment_migration.legacy_rules`，不再是当前有效合格线。
- 不得将未知旧成绩自动判成新标准已通过。