# get_margin_collateral_summary

<a id="rqdata-API-get_margin_collateral_summary"></a>
<a id="rqdata-API-get_margin_collateral_summary-params"></a>
<a id="rqdata-API-get_margin_collateral_summary-return"></a>
<a id="rqdata-API-get_margin_collateral_summary-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/stock_status.py` 中的 `get_margin_collateral_summary`（第 1715 行）。

```python
get_margin_collateral_summary(start_date=None, end_date=None, fields=None, market='cn')
```

获取融资融券担保品市场每日统计数据

## 参数

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`fields`** — `str | list[str], optional`

可选字段见下方返回，若不指定，则默认获取所有字段

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 date。
索引项说明：date（pandas.Timestamp, 日期）。
包含以下数据列：

- collateral_securities_value : float, 可充抵保证金证券市值（元）

- collateral_cash : float, 担保资金（元）

- total_collateral_value : float, 担保物总价值（元）

- avg_maintenance_margin_ratio : float, 平均维持担保比例（小数）

## 示例

获取 20260901 ~ 20260910 的融资融券担保品市场每日统计数据

```pycon
>>> rqdatac.get_margin_collateral_summary(20160901, 20160910)
            collateral_securities_value  collateral_cash  total_collateral_value  avg_maintenance_margin_ratio
date
2026-09-01                 8.137928e+12     4.807783e+11            8.618752e+12                      2.798733
2026-09-02                 8.011104e+12     4.764475e+11            8.487597e+12                      2.765491
2026-09-03                 8.020543e+12     4.890960e+11            8.509684e+12                      2.768521
2026-09-04                 7.931085e+12     4.773630e+11            8.408494e+12                      2.747705
2026-09-07                 8.053719e+12     4.677383e+11            8.521503e+12                      2.782270
2026-09-08                 8.063077e+12     4.723420e+11            8.535464e+12                      2.782355
2026-09-09                 8.061685e+12     4.582673e+11            8.519998e+12                      2.781595
2026-09-10                 7.982588e+12     4.706370e+11            8.453271e+12                      2.761390
```
