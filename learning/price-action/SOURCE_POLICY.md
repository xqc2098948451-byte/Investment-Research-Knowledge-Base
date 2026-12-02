# V3.0 课程知识来源、证据级别与核验政策

## 1. 资料来源（编号用于逐点教学卡）
| ID | 来源与用途 | 核验状态/使用限制 |
|---|---|---|
| B1 | Al Brooks, *Trading Price Action Trends* (Wiley)：趋势、K线、通道及推动回调 | 已定位参考书；具体正文、版次页码尚未逐课核验 |
| B2 | Al Brooks, *Trading Price Action Trading Ranges* (Wiley)：区间、突破、入场与管理 | 同上；不得把本项目的价格规则称为作者原话 |
| B3 | Al Brooks, *Trading Price Action Reversals* (Wiley)：反转、Always In | 同上；不同时间框架需要注明 |
| G1 | Brooks官方[术语表](https://www.brookstradingcourse.com/price-action-trading-terms-glossary/) | 已确认存在公开定义；逐点引用仍需逐项核对 |
| C1 | [CME Group Education](https://www.cmegroup.com/education.html)：风险和交易机制辅助 | 泛目录，具体结论必须另指到对应页面 |
| D1 | [Binance Public Data](https://github.com/binance/binance-public-data)：BTCUSDT真实历史数据字段、区间和校验 | 提供数据获取规范；不表示本仓库已下载或校验样本 |
| W1 | [StockCharts ChartSchool: The Wyckoff Method](https://chartschool.stockcharts.com/table-of-contents/market-analysis/wyckoff-analysis-articles/the-wyckoff-method-a-tutorial) | 威科夫教育性**辅助来源**，非 Brooks、非威科夫原始手稿 |
| W2 | [Wyckoff Analytics: Wyckoff Method](https://www.wyckoffanalytics.com/wyckoff-method/) | 选修量价对照；不能从纯OHLC断言机构活动 |
| Q1 | Bailey、Borwein、López de Prado、Zhu, [The Probability of Backtest Overfitting](https://scholarworks.wmich.edu/math_pubs/42/)（2017）：多重策略选择与回测过拟合 | 2026-12-02核对摘要与论文入口；全文方法和统计教材仍待核验；不能据此宣称某策略有效 |

**来源分级：** A=直接核对原著正文/官方数据原始字段；B=官方公开术语或有出处的专业二级资料；C=项目自定教学约定；U=待验证观点。标 A 时要给出版本/章节或官方文件路径及核验日期。出版社目录只能证明“章节定位”，不能标 A。

## 2. 知识陈述必须二次标记
每个概念至少注明：（1）来源编号和核验级别；（2）陈述类别：F=观察事实、I=解释、H=未验证假设、V=有限数据验证结论，具体见 [观察与验证](docs/RESEARCH_VALIDATION.md)。

- **F 数据事实：** 必须有市场、现货/合约、周期、时区、已完成的观察截止和可复核数值。
- **I 价格解释：** 属于模型视角，写清位置、证据、反证；不能把推断写成实测订单。
- **H 策略假设：** 明确事前信号、执行条件、失效与样本设计。
- **V 有限验证：** 要有冻结规则、样本外证据、费用和结果局限；历史不保证未来。

## 3. Brooks术语常见的定义陷阱
- G1对 **breakout** 的定义允许K线最高/最低价越过有意义的先前价格；**收盘越过**是进一步的质量信息，不能将“不是收盘突破”误写成“没有任何突破”。
- G1的 **inside bar / outside bar、pullback、high 1 / high 2、setup / signal bar** 含有体系语境；若课堂使用简化规则或算法确认，标“项目自定”。
- “趋势”“区间”“始终持仓方向”等存在多个层级；说明是 Brooks 术语、经典高低点描述还是项目操作标签。
- 价格和K线不是逐笔成交或订单簿；不能直接推出“机构洗盘”“大单吸筹”“先止盈后止损”。

## 4. 18模块的来源定位（并非已逐页核验）
| 模块 | 主资料初始定位 | 补充或边界 |
|---|---|---|
| L1-01 | B1 K线与趋势K主题、G1 | D1 OHLC数据含义 |
| L1-02 | B1 连续K线相关主题、G1 | 内外包、跟进 |
| L1-03 | B1 推动与回调主题、G1 | 不宣称每次回调必延续 |
| L1-04 | B1 趋势与区间主题、G1 | 经典高低点语言为基础而非“预测” |
| L1-05 | B1/B2 支阻主题、G1 | 区域与时点 |
| L1-06 | B1/B2 突破主题、G1 | “越过”与“收盘/持续性”分开 |
| L2-01 | B1 摆动与双腿主题、G1 | 候选/确认可用自定机制，需标记 |
| L2-02 | B1 趋势线、通道与回调主题、G1 | 位置解释 |
| L2-03 | B2 交易区间主题、G1 | 不在L2教授真实入场执行 |
| L2-04 | B3 反转主题、G1 | 反转尝试≠确认成功 |
| L2-05 | B2 突破、失败与回踩主题、G1 | 不以事后收益评分 |
| L2-06 | B1/B3 背景和Always In主题、G1 | 条件与反证 |
| L3-01 | B1/B2 信号与二次入场主题、G1 | 必须逐个核对术语 |
| L3-02 | B2/B3 市场环境与筛选主题、G1 | 交易只在纸面进行 |
| L3-03 | B2 入场退出主题、C1 | 成交不确定性 |
| L3-04 | B2 交易数学主题、C1 | 成本、杠杆与模型假设 |
| L3-05 | B2 持仓及退出主题、C1 | 硬止损独立于收盘判断 |
| L3-06 | Q1论文摘要入口；独立统计教材与方法全文待核 | 样本外/费用/泄漏；B2不能替代统计教程 |

### 来源未核实时的处理
有术语但无可读原文：写“根据公开术语表可支持的定义”，或“教材待核验”；不能补写凭空页码与胜率。系统对比其它流派需另列 W1/W2 或相应原著，不许以 Brooks 标签伪装。不能提供足够来源时先教可验证价格事实并透明说明缺口。

## 5. 真实数据的特殊提示
Binance Public Data 的现货（SPOT）K线时间戳从 **2025-01-01** 起使用**微秒**，之前常见为毫秒；同一列不能无条件用毫秒解析。官方数据可能更新并附校验和，必须检查文件版本与散列。详见 [CASE_DATA_PROTOCOL.md](CASE_DATA_PROTOCOL.md)。

## 6. 知识库引用核验
- `knowledge/concepts/` 的74张卡片当前全部为`reference_draft`：沿用本文件主题级来源索引，**尚未逐点核对原著正文**，不能把卡片内容当作者原话。
- `knowledge/guides/` 的数值如写明“纯教学构造”，只为说明逻辑，不是Binance或交易所真实行情。
- 未来 `knowledge/cases/` 需要**每个真实案例自己的数据URL/文件名、哈希、UTC截止、市场类型和前视隔离记录**；没有这些证据须标为 `unverified`。
- 知识库检索过程不会为某个观点补足缺失的来源。出现冲突按 [知识维护规范](knowledge/MAINTENANCE.md) 进行可审计更正。

## 7. 尚未完成的任务
- 三本Brooks书逐知识点正文/版次核验；
- 数据实例的官方下载、字段与校验和核对；
- Q1统计方法教材核对与案例；
- 各教案的正式图表、教师讲义、保密试题。
没有完成这些步骤，不把“授课提纲”宣传为已充分核验的最终教材。