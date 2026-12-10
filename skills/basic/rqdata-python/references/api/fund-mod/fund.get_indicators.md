# fund.get_indicators

<a id="rqdata-API-fund-get_indicator"></a>
<a id="rqdata-API-fund-get_indicators-params"></a>
<a id="rqdata-API-fund-get_indicators-return"></a>
<a id="rqdata-API-fund-get_indicators-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_indicators`（第 1094 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_indicators(order_book_ids, start_date=None, end_date=None, fields=None, rule='ricequant', indicator_type='value', market='cn')
```

获取基金衍生数据

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`fields`** — `str | list[str], optional`

查询字段，可选字段见下方返回，默认返回所有字段

**`rule`** — `str, optional`

指定算法，目前仅支持 'ricequant'

**`indicator_type`** — `str, optional`

指标类别，取值 'value' 或 'rank'（默认 'value'）

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
标准版涵盖的衍生指标及频率如下，字段的组成方式为 “支持的频率_字段”，如 “日度累计收益” 字段名为 'daily_return'。货币基金仅支持部分衍生指标。

- return : 累计收益率（支持频率：daily、w1、m1、m3、m6、y2、y1、y3、y5、total、year）

- return_a : 累计收益率（年化）（支持频率同上）

- benchmark_return : 基准收益率（支持频率：daily、w1、m1、m3、m6、y2、y1、y3、y5、total）

- excess : 超额收益率（支持频率同 return）

- excess_a : 超额收益率（年化）（支持频率同上）

- excess_win : 超额胜率（支持频率：m3、m6、y2、y1、y3、y5、total）

- stdev_a : 波动率（年化）（支持频率：m3、m6、y2、y1、y3、y5、total）

- dev_downside_avg_a : 下行波动率 - 均值（年化）（支持频率同上）

- dev_downside_rf_a : 下行波动率 - 无风险利率（年化）（支持频率同上）

- mdd : 期间最大回撤（支持频率：m3、m6、y2、y1、y3、y5、total）

- excess_mdd : 期间超额收益最大回撤（支持频率同上）

- mdd_days : 最大回撤持续期（支持频率同上）

- recovery_days : 最大回撤恢复期（支持频率同上）

- max_drop : 最大单日跌幅（支持频率同上）

- max_drop_period : 最大连跌期数（支持频率同上）

- neg_return_ratio : 亏损期占比（支持频率同上）

- kurtosis : 峰度（支持频率同上）

- skewness : 偏度（支持频率同上）

- tracking_error : 跟踪误差（支持频率同上）

- var : VaR（支持频率同上）

- alpha_a : Alpha（年化）（支持频率同上）

- alpha_tstats : Alpha Tstat（支持频率同上）

- beta : Beta（支持频率同上）

- beta_downside : 下行 Beta（支持频率同上）

- beta_upside : 上行 Beta（支持频率同上）

- sharpe_a : Sharpe Ratio（年化）（支持频率同上）

- inf_a : Information Ratio（年化）（支持频率同上）

- sortino_a : Sortino Ratio（年化）（支持频率同上）

- calmar_a : Calmar Ratio（支持频率同上）

- timing_ratio : 择时比率（支持频率同上）

- benchmark : 指标计算基准/排名范围

## 示例

```pycon
>>> fund.get_indicators('000001',start_date=20200601,rule='ricequant',indicator_type='value',fields=['m3_alpha_a','m6_beta','benchmark'])
                      m3_alpha_a   m6_beta benchmark
order_book_id datetime
000001        2020-06-01   -0.017309  0.897002   偏股型基金指数
              2020-06-02   -0.032750  0.897575   偏股型基金指数
...
```

```pycon
>>> fund.get_indicators('000001',start_date=20200601,rule='ricequant',indicator_type='rank',fields=['m3_alpha_a','m6_beta','benchmark'])
                     m3_alpha_a   m6_beta benchmark
order_book_id datetime
000001        2020-06-01   555/1116  746/1015       偏股型
              2020-06-02   590/1116  749/1015       偏股型
...
```
