# Price Action Dual Path Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 让价格行为课程保留严谨的首次学习路径，同时让 GPT 能从真实问题定位到有边界、有来源状态的可用参考资料。

**Architecture:** 保留课程、考核和进度的既有权威文件；`knowledge/` 中的索引只负责定位，概念卡负责单点答案，指南负责跨概念排错，公开案例负责可追溯实例。用现有 Python 标准库测试守护关键查询链路与状态隔离。

**Tech Stack:** Markdown、JSON、Python 标准库、GitHub Actions。

**Spec:** [价格行为双路径设计](../specs/2026-11-12-price-action-dual-path-design.md)

## Global Constraints

- 保留 18 模块与 74 个知识点 ID，不修改 `LEARNING_STATE.json`、`ASSESSMENT_STANDARD.md` 或保密考核材料。
- `reference_draft` 只在有实际核验的一手资料时才升级；公开复盘不得充当独立考核素材。
- 所有行情判断必须标记可见 UTC 截止，分清事前事实与事后信息。
- 不承诺统计优势，不把 OHLC 当逐笔路径，不新增必修流派。

## Review Focus

- 用户输入“突破后收回”等口语表述时，检索应命中对应问题路由；Task 1 测试。
- 查询越级知识时，不应被表述为完成学习或考试；Task 1 文档测试。
- 找不到概念或缺少原著核验时，回答应写明证据不足；Task 2 内容检查。
- 同根触及止盈与止损时，不得推断根内先后；Task 2 内容检查。
- 新公开案例一旦揭示后续结果，不应标记为可用盲测；Task 3 测试。

---

### Task 1: 明确 GPT 双模式和症状路由

**Files:**
- Modify: `README.md`, `GPT_CONTEXT_MAP.md`, `knowledge/HOW_TO_USE.md`
- Modify if required by route findings: `knowledge/PROBLEM_INDEX.md`, `knowledge/problem_routes.json`
- Test: `scripts/test_knowledge_lookup.py`

**Interfaces:**
- Consumes: 既有 `search_knowledge.lookup(query: str)` 与 `problem_routes.json`。
- Produces: GPT 查询输出契约（直接答案、可见事实、误区、精确链接、来源状态）和问题到概念的可追溯入口。

- [ ] **Step 1: 在 `scripts/test_knowledge_lookup.py` 写新增断言**，覆盖“突破后收回”“同根止盈止损”“未来摆动确认”及 36 条问题索引/JSON 路由一致性；测试不得读取或修改学习成绩。
- [ ] **Step 2: 运行 `python -m unittest scripts.test_knowledge_lookup -v`**，确认新增路由断言如有缺口会失败；若现有路由均已满足，则记录基线通过，避免为通过而改写既有正确路由。
- [ ] **Step 3: 更新三个入口文件**，说明学习、查询、开放复盘、正式考核的分流与 GPT 的短答结构；仅修复 Step 1 发现的路由缺口。
- [ ] **Step 4: 重跑该测试及 `python scripts/validate_repository.py`**，应无 ERROR；检查 `LEARNING_STATE.json` blob 未变。
- [ ] **Step 5: 提交此独立改动。**

### Task 2: 深化代表性概念与跨概念指南

**Files:**
- Modify: `knowledge/concepts/L1-06.02.md`, `knowledge/concepts/L1-01.01.md`, `knowledge/concepts/L2-01.03.md`, `knowledge/concepts/L3-06.03.md`
- Modify: `knowledge/guides/BREAKOUT.md`, `knowledge/guides/STOP-AND-OHLC.md`, `knowledge/guides/BACKTEST-LEAKAGE.md`
- Test: `scripts/test_knowledge_lookup.py`

**Interfaces:**
- Consumes: Task 1 的查询输出契约与现有 74 个稳定路径。
- Produces: 三条示范链路各自的判定条件、反例/未知信息、来源状态和对照跳转。

- [ ] **Step 1: 加测试检查示范链路的概念路径、来源状态与指南真实存在**；保留未核验卡片的 `reference_draft`。
- [ ] **Step 2: 运行测试确认能识别缺少的内容结构。**
- [ ] **Step 3: 根据可实际读取的一手资料修订上述卡片和指南**；书中独有定义若未获得原文，明确为课程解释而非原著引文；同根 OHLC 与前视偏差写明可知性边界。
- [ ] **Step 4: 运行知识检索测试与全库校验**，人工核对每个新增外部链接和其所支持的具体命题。
- [ ] **Step 5: 提交概念和指南改动。**

### Task 3: 建立可追溯公开复盘样例

**Files:**
- Create: `knowledge/cases/<稳定案例ID>.md`
- Modify: `knowledge/cases/README.md`, `knowledge/PROBLEM_INDEX.md` 与命中知识卡的对照链接
- Test: `scripts/test_knowledge_lookup.py`

**Interfaces:**
- Consumes: `knowledge/cases/TEMPLATE.md`、`CASE_DATA_PROTOCOL.md` 与 Task 2 概念判定。
- Produces: 至少一条公开真实行情的事前/事后分栏实例；数据不可用于保密考核。

- [ ] **Step 1: 先选能公开、能复核的历史样本**，从交易所或其他原始市场数据来源核对品种、数据类型、UTC 开盘和收盘、OHLC、公开 URL；禁止使用既有保密分区。
- [ ] **Step 2: 写案例静态测试**，要求来源、观察截止、所展示 OHLC、事前可知/事后已知、`review` 用途和非盲测标识存在。
- [ ] **Step 3: 运行测试并确认新案例缺失时失败。**
- [ ] **Step 4: 按模板写案例并接入索引/卡片**；若无法核实样本，不制造替代数据，明确报告这一验收项未完成。
- [ ] **Step 5: 运行检索测试和 `python scripts/validate_repository.py`**，人工复算关键 OHLC 与时间边界；提交案例改动。

### Task 4: 整体核验与交付

**Files:**
- Modify if needed: `CHANGELOG.md`, `docs/CONTENT_READINESS.md`

**Interfaces:**
- Consumes: Tasks 1–3 成果。
- Produces: 可审阅的独立 PR 与准确的内容成熟度说明。

- [ ] **Step 1: 更新变更记录与资料成熟度**，只写实际完成/核验范围。
- [ ] **Step 2: 执行 `python scripts/validate_repository.py` 和 `python -m unittest discover -s scripts -p 'test_*.py' -v`**，检查 `git diff`、74 ID、STATE 原始 blob、链接与外部来源。
- [ ] **Step 3: 将分支推送并建立 PR**，写明查询示例、测试结果、来源局限与仍待核验内容；不合并。
