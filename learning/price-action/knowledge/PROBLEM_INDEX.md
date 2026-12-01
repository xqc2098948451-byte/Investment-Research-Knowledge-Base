# 实践问题 → 知识定位索引

> **先从你遇到的困惑进入，不必知道术语或课程等级。** 本表是初始路由；若问题不明确，优先用 [四类陈述指南](guides/FACT-VS-INTERPRETATION.md) 把时点、事实和解释分开，再确定真正的薄弱知识点。

操作：找到最接近的问题 → 看排错指南 → 按具体知识卡检查 → 若仍有分歧，携带时间/市场/已知K线提问 GPT。**查询不改变学习进度、不算考核。**

## A. K线、数据与可知性

| 现实中遇到的问题 | 优先排查 | 相关知识点 | 第一件事 |
|---|---|---|---|
| 看不懂一根K线的时间含义 | [排错指南](guides/FACT-VS-INTERPRETATION.md) | [L1-01.01](concepts/L1-01.01.md) / [L1-01.04](concepts/L1-01.04.md) | 先核对数据类型、UTC开盘与已完成K线截止，别拿尚未收盘的临时值下结论。 |
| 长上影线是不是主力出货？ | [排错指南](guides/FACT-VS-INTERPRETATION.md) | [L1-01.03](concepts/L1-01.03.md) / [L2-06.04](concepts/L2-06.04.md) | 影线是OHLC事实，不直接证明谁在何时下单。 |
| 为什么连续阳线却说趋势不强？ | [排错指南](guides/TREND-VS-RANGE.md) | [L1-02.01](concepts/L1-02.01.md) / [L1-02.02](concepts/L1-02.02.md) / [L2-02.03](concepts/L2-02.03.md) | 区分同色K线与较大窗口净位移、重叠和回调。 |
| 内包线和外包线到底怎么判？ | [排错指南](guides/FACT-VS-INTERPRETATION.md) | [L1-02.03](concepts/L1-02.03.md) | 固定相邻两根高低价与相等边界的判定约定。 |
| 能从4小时K线判断先止损还是先止盈吗？ | [排错指南](guides/STOP-AND-OHLC.md) | [L1-01.01](concepts/L1-01.01.md) / [L3-03.03](concepts/L3-03.03.md) | OHLC不提供根内有序价格路径，需更细数据或保守假设。 |
| 市场事实和我的解释总是混在一起 | [排错指南](guides/FACT-VS-INTERPRETATION.md) | [L2-06.04](concepts/L2-06.04.md) / [L3-06.05](concepts/L3-06.05.md) | 先写事实，再写模型解释、可反证条件与尚未验证的假设。 |

## B. 趋势、回调与结构

| 现实中遇到的问题 | 优先排查 | 相关知识点 | 第一件事 |
|---|---|---|---|
| 短期下跌是不是大趋势反转了？ | [排错指南](guides/TREND-VS-RANGE.md) | [L1-04.04](concepts/L1-04.04.md) / [L2-06.02](concepts/L2-06.02.md) | 较大窗口与局部方向可以同时不同，先统一尺度。 |
| 这里应该叫趋势还是震荡？ | [排错指南](guides/TREND-VS-RANGE.md) | [L1-04.03](concepts/L1-04.03.md) / [L2-03.01](concepts/L2-03.01.md) / [L2-06.01](concepts/L2-06.01.md) | 比较净位移、重叠、双向往返，不能单看最后一根。 |
| 看起来上涨，其实只是反弹？ | [排错指南](guides/PULLBACK-VS-REVERSAL.md) | [L1-03.01](concepts/L1-03.01.md) / [L1-03.02](concepts/L1-03.02.md) / [L2-06.02](concepts/L2-06.02.md) | 把局部运动放回事前已知的较大推动中。 |
| 回调和反转有什么区别？ | [排错指南](guides/PULLBACK-VS-REVERSAL.md) | [L1-03.02](concepts/L1-03.02.md) / [L2-04.03](concepts/L2-04.03.md) / [L2-04.04](concepts/L2-04.04.md) | 先识别原趋势，分开反转尝试与新趋势持续证据。 |
| 什么时候才能确认摆动高低点？ | [排错指南](guides/SWING-CONFIRMATION.md) | [L2-01.01](concepts/L2-01.01.md) / [L2-01.03](concepts/L2-01.03.md) | 右侧确认规则必须事前定义，没出现的未来K线不能提前使用。 |
| HH/HL、LH/LL互相矛盾怎么办？ | [排错指南](guides/SWING-CONFIRMATION.md) | [L2-01.02](concepts/L2-01.02.md) / [L2-01.04](concepts/L2-01.04.md) | 先确认比较的是同级别摆动点，避免跨级别混用。 |
| 画好的趋势线经常被打破 | [排错指南](guides/TREND-VS-RANGE.md) | [L2-02.02](concepts/L2-02.02.md) / [L2-02.04](concepts/L2-02.04.md) | 画线规则和触点必须在当时可得，突破候选线不是趋势立即反转。 |
| 为什么感觉趋势衰弱但迟迟不反转？ | [排错指南](guides/PULLBACK-VS-REVERSAL.md) | [L2-02.04](concepts/L2-02.04.md) / [L2-04.01](concepts/L2-04.01.md) / [L2-04.03](concepts/L2-04.03.md) | 减弱、停顿、挑战和新趋势是不同层次判断。 |

## C. 突破、失败与支阻

| 现实中遇到的问题 | 优先排查 | 相关知识点 | 第一件事 |
|---|---|---|---|
| 突破了前高，为什么说还没站稳？ | [排错指南](guides/BREAKOUT.md) | [L1-06.01](concepts/L1-06.01.md) / [L1-06.02](concepts/L1-06.02.md) | 越过价位、收盘留在价外、后续延续要分开。 |
| 刚突破就回到原区间了 | [排错指南](guides/BREAKOUT.md) · [公开行情样例](cases/CASE-20240111-001.md) | [L1-06.04](concepts/L1-06.04.md) / [L2-05.03](concepts/L2-05.03.md) | 先记越界后回落的事实，再依据背景判断失败强度。 |
| 怎么判断突破有没有跟进？ | [排错指南](guides/BREAKOUT.md) | [L1-06.03](concepts/L1-06.03.md) / [L2-05.01](concepts/L2-05.01.md) / [L2-05.02](concepts/L2-05.02.md) | 不能在突破那根就知道下一根是否跟进；观察已完成后续K线。 |
| 突破后回踩是支阻互换吗？ | [排错指南](guides/SUPPORT-RESISTANCE.md) | [L2-05.04](concepts/L2-05.04.md) / [L1-05.03](concepts/L1-05.03.md) | 原边界事前冻结，角色互换需观察响应，不能先认定。 |
| 支撑阻力到底画一条线还是一个区？ | [排错指南](guides/SUPPORT-RESISTANCE.md) | [L1-05.02](concepts/L1-05.02.md) / [L1-05.03](concepts/L1-05.03.md) | 查看过去反应的分布与画法，先定义区域和判定边界。 |
| 价格碰到阻力却继续上涨 | [排错指南](guides/SUPPORT-RESISTANCE.md) | [L1-05.01](concepts/L1-05.01.md) / [L1-05.04](concepts/L1-05.04.md) / [L2-05.04](concepts/L2-05.04.md) | 阻力是候选反应区，不是保证反向的公式。 |
| 只因区间边界被越过就认为新趋势成立 | [排错指南](guides/BREAKOUT.md) | [L2-03.04](concepts/L2-03.04.md) / [L2-04.04](concepts/L2-04.04.md) / [L2-05.01](concepts/L2-05.01.md) | 突破事实与新趋势证据不等价，继续观察跟进/回测。 |

## D. 交易形态与执行

| 现实中遇到的问题 | 优先排查 | 相关知识点 | 第一件事 |
|---|---|---|---|
| 形态看对了，为什么交易还是失败？ | [排错指南](guides/SIGNAL-CONTEXT.md) | [L3-01.02](concepts/L3-01.02.md) / [L3-01.04](concepts/L3-01.04.md) / [L3-02.04](concepts/L3-02.04.md) | 区分价格解释、交易位置、成交与风险，不以事后方向替代交易规则。 |
| 信号K线出现就算入场了吗？ | [排错指南](guides/SIGNAL-CONTEXT.md) | [L3-01.01](concepts/L3-01.01.md) / [L3-03.01](concepts/L3-03.01.md) | 必须有触发与成交假设，未触发不等于交易发生。 |
| H1/H2 和第二个高点是一回事吗？ | [排错指南](guides/SIGNAL-CONTEXT.md) | [L3-01.03](concepts/L3-01.03.md) / [L2-01.01](concepts/L2-01.01.md) | 按体系的回调尝试语境核对，不能把任意第二个高点叫H2。 |
| 不满足规则时应该继续等还是交易？ | [排错指南](guides/SIGNAL-CONTEXT.md) | [L3-02.04](concepts/L3-02.04.md) / [L3-03.02](concepts/L3-03.02.md) | 清晰的事前放弃条件本身是有效决策。 |
| 已经入场，能不能等收盘再止损？ | [排错指南](guides/STOP-AND-OHLC.md) | [L3-03.03](concepts/L3-03.03.md) / [L3-05.04](concepts/L3-05.04.md) | 结构收盘判定不能代替事前规定的风险保护。 |
| 止损被扫、滑点太大怎么办？ | [排错指南](guides/STOP-AND-OHLC.md) | [L3-03.03](concepts/L3-03.03.md) / [L3-04.04](concepts/L3-04.04.md) | 止损触发不是成交保证；记录订单方式和实际风险假设。 |
| 移动止损总被扫出来 | [排错指南](guides/RISK-AND-COST.md) | [L3-05.02](concepts/L3-05.02.md) / [L3-05.04](concepts/L3-05.04.md) | 规则先冻结，区分策略设计、执行偏离和事后后悔。 |
| 目标设置为2R为什么仍亏？ | [排错指南](guides/RISK-AND-COST.md) | [L3-04.03](concepts/L3-04.03.md) / [L3-06.02](concepts/L3-06.02.md) | 盈亏比与胜率分开，必须计算净结果分布。 |
| 仓位与杠杆怎么配合风险预算？ | [排错指南](guides/RISK-AND-COST.md) | [L3-04.01](concepts/L3-04.01.md) / [L3-04.02](concepts/L3-04.02.md) / [L3-04.05](concepts/L3-04.05.md) | 按账户风险与止损距离算仓位，不用杠杆替代风险控制。 |

## E. 统计、记录与来源

| 现实中遇到的问题 | 优先排查 | 相关知识点 | 第一件事 |
|---|---|---|---|
| 回测很好但实盘或新时期失效 | [排错指南](guides/BACKTEST-LEAKAGE.md) | [L3-06.03](concepts/L3-06.03.md) / [L3-06.04](concepts/L3-06.04.md) / [L3-06.05](concepts/L3-06.05.md) | 先查样本泄漏、调参次数、真实执行成本与适用期。 |
| 为什么不同历史测试给出相反结论？ | [排错指南](guides/BACKTEST-LEAKAGE.md) | [L3-06.02](concepts/L3-06.02.md) / [L3-06.05](concepts/L3-06.05.md) | 报告样本边界、成本、误差与试验选择，不要只挑有利子样本。 |
| 回测使用未来的摆动确认是否合理？ | [排错指南](guides/BACKTEST-LEAKAGE.md) | [L2-01.03](concepts/L2-01.03.md) / [L3-06.03](concepts/L3-06.03.md) | 确认信息在什么时候变得可知，就最早只能在那时触发规则。 |
| 复盘时记不清当时为什么做判断 | [排错指南](guides/BACKTEST-LEAKAGE.md) | [L3-06.01](concepts/L3-06.01.md) / [L2-06.03](concepts/L2-06.03.md) | 固定当时截止、事前规则、原判断及版本；勿用后来认知改旧记录。 |
| SMC 说扫流动性，能从K线看出机构行为吗？ | [排错指南](guides/FACT-VS-INTERPRETATION.md) | [L2-06.04](concepts/L2-06.04.md) / [L3-06.05](concepts/L3-06.05.md) | 仅凭OHLC多为模型推断，不是直接读取真实订单簿。 |
| 发现仓库知识与作者原文说法不同怎么办？ | [排错指南](guides/FACT-VS-INTERPRETATION.md) | [L1-06.01](concepts/L1-06.01.md) / [L2-06.04](concepts/L2-06.04.md) | 分开原著原话、二级资料、课程自定算法和待验证说法，按来源政策纠错。 |

## 不在本表里的问题
- **知道知识点编号或术语：** [74个知识点索引](INDEX.md) 或 [术语别名表](GLOSSARY.md)。
- **想把真实复盘沉淀为新知识：** [案例索引](cases/README.md) 与 [记录模板](cases/TEMPLATE.md)。
- **找不到、说法互相矛盾：** 先提供你所观察到的市场、时间截点、事实和问题；GPT应在 [查询流程](HOW_TO_USE.md) 下核对资料，找不到就标记“知识缺口”，不能编造既有条目。
