# fund.get_snapshot

<a id="rqdata-API-fund-get_snapshot"></a>
<a id="rqdata-API-fund-get_snapshot-params"></a>
<a id="rqdata-API-fund-get_snapshot-return"></a>
<a id="rqdata-API-fund-get_snapshot-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_snapshot`（第 1202 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_snapshot(order_book_ids, fields=None, rule='ricequant', indicator_type='value', market='cn')
```

获取基金的最新数据

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`fields`** — `str | list[str], optional`

查询字段，例如 'daily_return'、'm3_return'、'benchmark'；默认 None，返回全部字段。

**`rule`** — `str, optional`

指定算法，目前仅支持 'ricequant'

**`indicator_type`** — `str, optional`

指标类别，取值 'value' 或 'rank'（默认 'value'）

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame | None
没有最新指标数据时返回 None。
标准版涵盖的衍生指标及频率如下，字段的组成方式为 “支持的频率_字段”，如 'daily_return'。货币基金仅支持部分衍生指标。

- return : 累计收益率

- return_a : 累计收益率（年化）

- benchmark_return : 基准收益率

- excess : 超额收益率

- excess_a : 超额收益率（年化）

- excess_win : 超额胜率

- stdev_a : 波动率（年化）

- dev_downside_avg_a : 下行波动率 - 均值（年化）

- dev_downside_rf_a : 下行波动率 - 无风险利率（年化）

- mdd : 期间最大回撤

- excess_mdd : 期间超额收益最大回撤

- mdd_days : 最大回撤持续期

- recovery_days : 最大回撤恢复期

- max_drop : 最大单日跌幅

- max_drop_period : 最大连跌期数

- neg_return_ratio : 亏损期占比

- kurtosis : 峰度

- skewness : 偏度

- tracking_error : 跟踪误差

- var : VaR

- alpha_a : Alpha（年化）

- alpha_tstats : Alpha Tstat

- beta : Beta

- beta_downside : 下行 Beta

- beta_upside : 上行 Beta

- sharpe_a : Sharpe Ratio（年化）

- inf_a : Information Ratio（年化）

- sortino_a : Sortino Ratio（年化）

- calmar_a : Calmar Ratio

- timing_ratio : 择时比率

- benchmark : 指标计算基准/排名范围

## 示例

获取基金最新衍生指标值

```pycon
>>> fund.get_snapshot('000001')
                     benchmark  daily_benchmark_return  daily_excess  daily_excess_a  ...  y5_tracking_error    y5_var year_return  year_return_a
order_book_id datetime                                                                    ...
000001        2021-01-27   偏股型基金指数                     0.0     -0.009129       -2.300567  ...           0.062154 -0.016652    0.038263       0.691631
```

获取基金最新衍生指标排名（以下为历史返回示例）

```pycon
>>> fund.get_snapshot('000001', indicator_type='rank')
                         benchmark daily_benchmark_return daily_excess daily_excess_a
order_book_id datetime
000001        2021-01-27       偏股型                 1/1528    1382/1528      1382/1528
...
```
