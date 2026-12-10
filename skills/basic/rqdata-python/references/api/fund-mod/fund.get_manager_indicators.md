# fund.get_manager_indicators

<a id="rqdata-API-fund-get_manager_indicators"></a>
<a id="rqdata-API-fund-get_manager_indicators-params"></a>
<a id="rqdata-API-fund-get_manager_indicators-return"></a>
<a id="rqdata-API-fund-get_manager_indicators-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_manager_indicators`（第 1310 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_manager_indicators(manager_ids, start_date=None, end_date=None, fields=None, asset_type='stock', manage_type='all', rule='ricequant', market='cn')
```

获取基金经理人的衍生数据

## 参数

**`manager_ids`** — `str | list[str]`

基金经理代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，start_date ,end_date 不传参数时默认返回所有数据

**`fields`** — `str | list[str], optional`

查询字段，可选字段见下方返回，默认返回所有字段

**`asset_type`** — `str, optional`

在管基金类型，默认为 stock。stock - 股票型，bond - 债券型

**`manage_type`** — `str, optional`

管理方式，默认为 all。independent - 独立管理，all - 所有参与管理

**`rule`** — `str, optional`

指定算法，目前仅支持 'ricequant'

**`market`** — `str, optional`

指定市场，目前仅有中国市场('cn')的基金经理人衍生数据

## 返回

pandas.DataFrame
标准版涵盖的衍生指标及频率如下，字段的组成方式为 “支持的频率_字段”，如 'daily_return'.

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

- benchmark : 指标计算基准

## 示例

```pycon
>>> fund.get_manager_indicators('101000932',fields=['daily_return','total_calmar_a'],start_date='2018-02-06',end_date='2018-02-12',manage_type='independent',asset_type='stock')
                   daily_return  total_calmar_a
manager_id datetime
101000932  2018-02-06     -0.031451        0.006801
101000932  2018-02-07     -0.021206        0.006622
...
```
