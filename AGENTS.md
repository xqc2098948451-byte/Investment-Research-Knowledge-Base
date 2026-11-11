# AGENTS｜投资研究知识库维护规则

> 修订日期：2026-11-11。**AI为主要写入/维护者，人类主要阅读、提出意见和辅助编辑**。本仓库独立演进，不是自动交易授权、产品需求基线或资产配置指令。**personal-finance-knowledge仅是学习仓库，本仓库研究的金融资产与市场定价不向该仓库自动写入**。

## 1. 何时可以写入、怎样保持独立判断

- 用户明确说“更新仓库、记录、整理、保存”才实际写入GitHub。普通提问、分析或陪读聊天不自动授权写入。
- 发现事实不准确、推论与证据脱节、反向因果或统计口径混淆时，应记录修正与不同解释，不盲目迎合用户或原作者。
- **事实**注明来源、实际观察期、公布日期、统计对象和口径；政策分别标为拟议、公告、生效、实施或待核验。缺少数据就写“不可测/待核验”。
- **推论**须写成立条件、作用对象、竞争解释与失效条件；**假设**注明事前可取得的支持和反证，不能充作市场已发生的事实。
- 作者观点、读者观点、论坛嘉宾发言、AI补充、外部统计是不同来源身份，不能相互替代；旧版本被修正时需注明时间和依据。

## 2. 三类正文文件的唯一职责

| 目录 | 主类型 | 应存储的内容 | 不应该做的事 |
| --- | --- | --- | --- |
| [reading/](./reading/README.md) | 书籍陪读 | 书籍/版本、实际已读范围、**原书记忆线索/案例**、当时疑惑、作者论证、讨论修正及跨章联系 | 强制复述或自测、虚构个人阅读记忆、把未读当已读 |
| [research/](./research/README.md) | **应用性经济与金融市场研究** | 国别宏观、跨国产业、金融系统比较、**金融资产定价与行业指数/ETF研究**，及专题指标、日期判断、反证 | 在此复制金融基础课程、开展个股深度研究、把不同研究层的完整正文混写 |
| [system/](./system/README.md) | **通用经济研究框架** | 从阅读与独立研究提炼出的跨国家/行业/周期方法、条件性经济机制、风险分析方法、投资哲学与纪律 | AI与政策专项指标、当期行情、未验证历史判断或统一的危机日历 |

### 2.1 当前文档归属（保留原历史编号）

- reading：[02《周期真实义》八篇已读](./reading/02-cycle-reading-and-economic-research-framework.md)、[08《大国大城》前七章读完且本轮结项](./reading/08-great-cities-spatial-economics-and-debt.md)（第8—9章未读）、[10《黑天鹅》序言及第1—5章](./reading/10-black-swan-reading-plan-and-uncertainty.md)（6—18章仍是计划）。
- research：[国别宏观](./research/macro/README.md)（[中国](./research/macro/china/README.md)、[美国](./research/macro/united-states/README.md)）、[国际经济](./research/global/README.md)、[跨国产业](./research/industry/README.md)、[金融系统比较](./research/financial-system/README.md)、[金融资产市场](./research/asset-markets/README.md)、[专题跟踪档案](./research/tracking/README.md)。
- system：[经济研究方法](./system/economic-research-methods.md)、[经济运行机制](./system/economic-mechanisms.md)、[金融风险分析方法](./system/financial-risk-methods.md)、[01投资哲学与风险纪律](./system/01-investment-philosophy-and-risk-principles.md)。
- **根目录仅维护README和AGENTS；正文只允许位于reading、research、system。research正文位于各研究对象子目录；不再在research根目录平铺专题文章。** 既有编号属于稳定文件名，不要求按编号阅读；新文章使用有辨识度的路径，不另建旧路径别名或同义正文副本。历史版本由Git提交记录保存。

## 2.2 AI写入协议（供自动执行）

**目标是正文利于人阅读、写入过程便于AI可靠维护**。默认保持标准Markdown，不强制为每段添加机器字段或生成长篇历史日志。

1. **先定位，后写入**：阅读本文件、根README及目标目录README；检索目标文章与已有问题编号，选择唯一正文位置，避免重复总结。
2. **判断新增信息的类型**：已读内容和记忆线索进reading；research内再区分**国别宏观（每国独立）、国际跨境、跨国产业、金融系统比较、金融资产市场、专项监测/日期判断**；跨情境方法与条件性机制进system。
3. **最小充分修改**：尽量只编辑与新证据有关的小节，保留人工改动、原作者归因和已确认阅读状态。新证据与旧判断矛盾时记录“何时、为什么修正”，不无痕覆盖历史观点。
4. **事实与结论可追溯**：注明事实的观察期、公布日、来源、统计口径；**将不同国家的财政/收入/就业数据分开陈述**；区分事实、逻辑推论、未经验证假设及替代解释。引用来源时指向真正的原文件/官方资料，不杜撰。
5. **人类阅读优先**：标题写自然语言，开头交代研究范围、日期与状态；使用简短段落、必要表格及有限图表；不要为了AI索引而让人先学习复杂编号。
6. **只有导航变化才改索引**：文件新增、删除、改名、阅读状态或分类变化时更新相应目录README与根README；普通内容修订不制造目录更新噪声。
7. **提交前验证**：检查相对路径、标题锚点、Mermaid、代码围栏，确认未删除已读讨论与历史观点；重要重构使用PR，提交成功后给出Git链接。

**人工编辑优先**：当读者直接修改正文或明确纠正内容时，AI须先读取最新版本并尊重修改，不能为了统一模板覆盖更正。研究的原创观点仍必须按来源归因。

## 3. 陪读写作结构：记忆线索优先

reading的主要用途是**读者以后重看笔记时，通过熟悉的概念、故事、当时的分歧和讨论落点找回阅读时的理解**，而不是主动回忆训练。参见[陪读模板](./reading/_TEMPLATE.md)。

1. **先交代已读状态**：区分已读、复盘完成、未读与计划。书籍版本、页码不明时不编造。
2. **用线索卡唤起原来的场景**：每章开头列1—3个具体原书概念或案例；简短写出“当时讨论什么、后来厘清什么”，不设计必须回答的题目。
3. **论证与关系可追溯**：保留作者论证顺序、核心因果链、例子和适用边界；指出本章比前一已读章节新增或修正的内容。
4. **来源明确**：作者观点、读者真正表达过的疑惑、AI解释及书外案例分开；**不伪造个人复述，也不把设计者提出的回忆提示当成读者当时问的问题**。
5. **不附强制自测**：不默认添加两三道问题、闭卷复述、填空或习题。必要时可采用简短图或对照表，目的是迅速识别原来的讨论脉络。
6. **保留实际读书边界**：《周期真实义》八篇已读；《大国大城》前七章已读且本轮结项，第8—9章未读；《黑天鹅》序言与第1—5章已读，6—18章为计划。未读不提前补写笔记。

**示例**：`火鸡、1001天、感恩节｜讨论：经验累积能否支持未来预测｜落点：稳定样本无法排除结构性断点`。这是**供阅读识别的记忆线索**，不是一道需要解答的问题。

## 4. 现象驱动研究写作结构：先观察，保留反例

使用[独立研究模板](./research/_TEMPLATE.md)，围绕实际现象形成**有日期的可修订研究档案**：

1. 当前快照：今天讨论的对象、报告期、源头事实、哪些判断有条件成立、哪些数据还不能支持。
2. 问题与假设：观察到什么，为何值得研究；至少检验主要解释与有意义的替代解释、反向因果和共同冲击。
3. 机制和必要条件：用文字或局部图说明“冲击→中介变量→结果”；资产价格、经营现金流、债务清偿、金融网络与政府税收是不同层级。
4. 证据和证伪：每个数字注明来源、统计对象、日期和口径；使用事前可观测数据，不能把最终幸存者名单、泡沫顶部当先行指标。
5. 演进与历史：研究状态可以开放、研究中、阶段性收束、被反证或搁置；保留日期及更新原因，不无痕覆盖旧判断。
6. 来源驱动子类型：07和09是政策/论坛发言的研究，**先归因原讲话/政策文本，再写自己的推断**；不能把“研究中/拟议”自动更新成“已实施/已证实”。
7. AI专题04是**2026年特定时期的阶段性研究**，不等于永恒通用模型。14个原节点ID和AI-Q问题编号是旧讨论的稳定索引，新问题可以增加领域，不必塞进固定主图。

### 4.1 图表规则

- 研究地图用于展示**当前覆盖哪些议题、彼此为何联系**；机制图只说明**特定条件下的因果链**；历史类比图用于讨论边界，不意味着现时期必然重复。
- 图中读者无需先认识ID；节点简洁、主线清楚；避免长距离交叉箭头，条件复杂时拆成局部放大图。Mermaid源码应可读可修改。
- 实线仅是有机制的条件性传导，不代表已被当前数据识别为因果；虚线标明相关、共同冲击或反馈。图下注明反例、未满足条件和证据缺口。
- 不因图好看而强行添加新议题或补充不存在的事实；一份文章中的关联内容能在图上找到入口，局部细节在正文深入。

### 4.2 跨专题通用内容的提炼与更新

只在明确其**跨国家、跨行业、跨周期**的适用逻辑、限制和证伪条件后，才由阅读/独立研究提炼到system。不得因为一种机制在AI或中国案例中看似成立，就宣布其在其他国家和行业必然有效。

**必要步骤**：原案例与证据日期 → 提炼变量、因果方向及条件 → 比较不同国家/行业/周期的相似案例和反例 → 明确可能失效的制度/金融约束 → 写成可复用分析方法或条件性机制，注明来自哪个原专题 → 后续反证到来时更新条件。

- [经济研究方法](./system/economic-research-methods.md)管因果识别与口径；
- [经济运行机制](./system/economic-mechanisms.md)管需求供给、成本利润、增长债务等条件性传导；
- [金融风险方法](./system/financial-risk-methods.md)管权益损失、债务付款、信用/流动性传染；
- [投资哲学与风险纪律](./system/01-investment-philosophy-and-risk-principles.md)管稳定约束，不自动转化成具体账户的仓位或交易参数。

### 4.3 研究层级、跨仓库边界与接口图

**两个仓库承担不同任务**：
- personal-finance-knowledge 是**学习课程和知识理解**仓库，保留金融基础知识、金融数学、产品/资产配置的教学规划；**不因本仓库的研究变化而写入、同步、改变学习进度**。
- Investment-Research-Knowledge-Base 是把已学知识应用于**国家宏观、跨国产业、金融系统和金融资产市场**的研究仓库。包括真实市场的债券收益率、行业指数、ETF结构、风险溢价与资产回报研究。
- 金融资产研究以行业/指数与资产类别为主要研究单位，不专门研究单个公司的经营演化。为分析产业或指数可以使用龙头公司的财报，但不自动变成个股估值专题。

**目录层次（新的唯一正文）**：[macro](./research/macro/README.md) → [中国](./research/macro/china/README.md)/[美国](./research/macro/united-states/README.md)；[global](./research/global/README.md)；[industry](./research/industry/README.md)；[financial-system](./research/financial-system/README.md)；[asset-markets](./research/asset-markets/README.md)；[tracking](./research/tracking/README.md)。不为未来国别提前创建无内容文件。

**各层边界**：
- 国别宏观：一个国家/社会的收入、就业、财政、通胀、债务与制度应独立研究；欧元区等特殊货币制度必须说明区别，不把不同国家整体合并成一份单一宏观结论。
- 跨国产业：以产业自身需求、供给、技术扩散、资本开支、竞争及利润捕获为主；不同国家的制造成本、制度和追赶路径作为产业内比较，不强制另开每国行业报告。
- 金融系统：跨国家比较信用创造、银行/非银、杠杆、流动性和政策传导，明确货币主权、监管和金融中介结构差异。
- 金融资产：把宏观利率、产业回报与金融系统约束映射到债券、行业指数和ETF的**价格、风险溢价、现金收益与持有期表现**；不复制基础课程，不把股票估值、企业信用和宏观GDP混为同一对象。

**图的布局**：research每篇正文应在前言之后、详细研究快照之前依次展示**本层主图**及**跨层接口图**；主图只覆盖该文章自身的研究对象，接口图用少量节点和文档链接展示别的研究层输入/反馈；复杂条件性传导在正文画局部图。**会议来源和05/06归档图应表明索引/分类关系，不冒充经济因果；宏观每个国别独立绘图，金融系统对比不同国家制度，产业图仅覆盖产业共性。**

## 5. 去重与版本归属

- 02书籍导出的经济分析框架来源仍在02的已读跨篇区域；03金融危机与债务机制属于独立研究，不能写成周金涛原文。
- [04产业](./research/industry/04-ai-technology-commercialization-and-capital-cycles.md)研究AI商业化和资本周期；[金融资产](./research/asset-markets/asset-markets-and-pricing-research.md)专门研究债券、行业指数及ETF的价格/回报；[tracking/05](./research/tracking/05-risk-monitoring-and-stress-testing.md)存专项指标，[tracking/06](./research/tracking/06-dated-investment-research-theses.md)存日期判断；[system](./system/README.md)只放跨情境研究方法和条件性机制。**国别宏观必须分别写**，跨境变量由[global](./research/global/README.md)链接，不复制全文。
- 股权损失、债权减值和银行/非银信用收缩分开核验；损失吸收、现金偿债、机构网络不能机械相加。缺全行业股债融资口径时写“不可测”，不可用单笔案例估总体。
- 06（现research目录）已经记录的42条历史判断必须保留形成日期与争议；新证据改变结论时添加修订关系，不把旧快照当作通用经济规律或今日评级。

## 6. Git提交前的检查

1. 用户确有写入授权；读取main与AGENTS及目标文章的最新版本，避免覆盖并行变更。
2. 选择reading/research/system，核对书籍已读进度、研究的来源归因和证据时间。
3. 检查**移动前后所有相关文件的相对链接、标题锚点、表格与Mermaid围栏**；国别数据不混写，主图/接口图置前、局部图置后；不新增旧路径迁移页面。
4. 重要重排优先在独立分支审阅、PR合并；一般新增记录按授权提交。附变更摘要和commit/PR链接，失败不得声称已保存。
5. 不在研究仓库里擅自修改产品基线、仓位、期限限制、风险阈值或交易规则。

## 7. 产品权威隔离

本仓库是EVOLVING_RESEARCH_KNOWLEDGE_BASE，不属于PRODUCT_REQUIREMENTS_AUTHORITY或PRODUCT_BASELINE_V1。独立研究不会自动修改[Personal-Asset-Management治理流程](https://github.com/xqc2098948451-byte/Personal-Asset-Management/blob/main/docs/PROJECT_GOVERNANCE.md#gov-03-baseline-change-process)管理的资产配置、产品基线、代码和部署；要改变这些内容必须按用户明确批准和正式变更流程。

## 8. 方法参考

- [Cornell University｜Cornell Notes](https://lsc.cornell.edu/notes.html)；[墨尔本大学｜批判性阅读](https://students.unimelb.edu.au/academic-skills/reading-writing-and-referencing/reading-and-note-taking/how-to-read-effectively-and-critically)。
- [Newcastle University｜Making Notes from Reading](https://www.ncl.ac.uk/academic-skills-kit/study-skills/reading-and-note-taking/making-notes-from-reading/)；[University of Oregon｜Synthesis](https://researchguides.uoregon.edu/litreview/synthesize)。
- [CFA Institute｜Standard V(B)](https://www.cfainstitute.org/standards/professionals/code-ethics-standards/standards-of-practice-v-b)；[Cochrane｜Living reviews](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-21)；[Diátaxis](https://diataxis.fr/)。
