# 独立计算与仓库校验工具

计算由工具完成，用户集中在经济机制、模型假设、市场证据和投资判断。这里是无第三方依赖、离线、只读输入的 Python 计算库；不保存账户信息、抓取行情或下单。所有金额同币种、同期间，利率/回报输入小数（5% 输入 0.05，150BP 输入 0.015），不在中间过程舍入。

## 调用方法

从仓库根目录执行：

~~~bash
python -m tools.calculators bond_metrics --json '{"face":100,"coupon_rate":0.02,"years":30,"ytm":0.03}'
python -m tools.calculators population_share --json '{"total":14.0489,"group":9.538,"total_change":-0.0339,"group_change":0.06,"years":10}'
python -m tools.calculators --help
~~~

工具输出原始参数与结果，AI解释单位、数据观察日、来源和适用边界；研究中的公式保留供理解/审计，重复算术交给工具。没有工具执行条件时，不将未计算结果写成已验证。

[框架](../framework/README.md)维护可复用的模型与适用条件，[专题](../topics/README.md)保留观测口径、输入值及情景表，[来源](../sources/README.md)保留原始出处。复算[人口情景表](../topics/china-urbanization-metropolitan-concentration-2026.md)的回归测试会核对已发布数值。

| 功能 | 操作名 | 输入边界 |
| --- | --- | --- |
| 实际回报、债务率、人口情景 | real_return / debt_ratio_next / population_share | 债务率采用期末GDP口径基本盈余、无存量流量调整；人口为条件情景 |
| 债券价格、久期、凸性、YTM、持有期收益 | bond_metrics / bond_yield / bond_hpr | 固定票息、整年/整付息期、付息日估值；不含违约、税费、非整数期限；不是ETF或合约直接估值 |
| 反向DCF | reverse_dcf | EV、折现率大于永续增长率；输入中间现金流现值；终值不等于确定预测 |
| 资金缺口 | funding_gap | 现金流、支出与融资不得重复；付息后OCF不再扣息；已扣维护支出的CFADS不再扣同项 |
| 仓位与分批风险 | position_size / position_risk | 线性合约、合约乘数、损失侧止损、费用与分批累计；止损情景不是最大可能亏损；不计算未核对产品的精确强平 |
| 统计、净R、回撤 | summary_stats / trade_expectancy / max_drawdown / pair_correlation / empirical_quantile / ar1_diagnostic | 描述统计、相关性、经验分位和AR(1)描述性半衰期；不等于平稳性/显著性检验或策略有效 |
| 保证金情景 | linear_margin_scenario | 单独线性仓位，输入明确的恒定维持保证金比例和抵押现金；不能替代交易所强平模型、全仓或分档计算 |
| 简化回测 | long_flat_backtest | 事先定义的收盘信号，下一收盘执行，持仓只参与其后收益；多头/空仓、比例换手成本、最后平仓；不含股息、利息、税或真实成交 |
| 组合与再平衡 | portfolio_periods / rebalance | 同币种对齐周期、无杠杆多头、固定权重周期再平衡、不含成本；回撤输入现金流已调整的财富序列 |

后续按实际问题补充模型（如正式平稳性和肥尾检验、完整样本外及成交仿真、合约条款、税务），不把占位函数或未经验证模型冒充完成。源码见[计算模块](./calculators/__init__.py)。

## 校验

~~~bash
python -m tools.validation.repository
python -m unittest discover -s tools/tests -v
(cd learning/finance && python scripts/validate_repo.py && python -m unittest discover -s tests -v)
(cd learning/price-action && python scripts/validate_repository.py && python -m unittest discover -s scripts -p 'test_*.py' -v)
~~~

[全仓库CI](../.github/workflows/validate-learning.yml)执行上述结构校验与测试。根校验离线检查 Markdown 相对路径、同仓库 GitHub `main` 文档链接和可解析锚点。文风仅提示正文开头集中出现的防御性否定措辞，篇幅由论证需要决定。回归测试覆盖人口、债券、反向估值及资金缺口等计算，公式变更须同步更新对应正文与测试。

[返回首页](../README.md)
