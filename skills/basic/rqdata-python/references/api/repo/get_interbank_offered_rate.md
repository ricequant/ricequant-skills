# get_interbank_offered_rate

<a id="rqdata-API-get_interbank_offered_rate"></a>
<a id="rqdata-API-get_interbank_offered_rate-params"></a>
<a id="rqdata-API-get_interbank_offered_rate-return"></a>
<a id="rqdata-API-get_interbank_offered_rate-example"></a>

模块：回购与同业利率。来源：`rqdatac/services/market_data.py` 中的 `get_interbank_offered_rate`（第 863 行）。

```python
get_interbank_offered_rate(start_date=None, end_date=None, fields=None, source='Shibor')
```

获取上海银行间同业拆放利率数据

## 参数

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期, 如 '2013-01-04'

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期, 如 '2014-01-04' 不传入 start_date ,end_date 则 默认返回最近三个月的数据

**`fields`** — `str | list[str], optional`

字段名称，默认获取全部字段。可选字段：

- ON : 隔夜

- 1W : 1 周

- 2W : 2 周

- 1M : 1 个月

- 3M : 3 个月

- 6M : 6 个月

- 9M : 9 个月

- 1Y : 1 年

**`source`** — `str, optional`

数据源，目前仅支持 Shibor

## 返回

pandas.DataFrame
索引为 date。
包含以下数据列：

- ON : float, 隔夜

- 1W : float, 1 周

- 2W : float, 2 周

- 1M : float, 1 个月

- 3M : float, 3 个月

- 6M : float, 6 个月

- 9M : float, 9 个月

- 1Y : float, 1 年

## 示例

获取一段时间的 Shibor 数据。

```pycon
>>> rqdatac.get_interbank_offered_rate(20230501,20230530)
```

ON     1W     2W     1M     3M     6M     9M     1Y
date
2023-05-04  1.658  1.963  1.979  2.294  2.414  2.501  2.582  2.636
2023-05-05  1.234  1.815  1.920  2.277  2.401  2.491  2.564  2.618
2023-05-06  1.095  1.745  1.764  2.259  2.393  2.481  2.548  2.603
2023-05-08  1.408  1.795  1.793  2.248  2.386  2.470  2.540  2.596
2023-05-09  1.239  1.825  1.813  2.235  2.377  2.462  2.529  2.583
2023-05-10  1.110  1.902  1.861  2.228  2.363  2.452  2.521  2.569
2023-05-11  1.102  1.803  1.818  2.212  2.349  2.439  2.502  2.548
2023-05-12  1.320  1.829  1.846  2.199  2.325  2.427  2.487  2.524
2023-05-15  1.523  1.874  1.909  2.189  2.311  2.419  2.474  2.508
2023-05-16  1.476  1.766  1.822  2.180  2.294  2.410  2.462  2.496
2023-05-17  1.540  1.844  1.870  2.160  2.288  2.403  2.454  2.490
2023-05-18  1.463  1.760  1.948  2.136  2.278  2.392  2.447  2.490
2023-05-19  1.408  1.910  2.062  2.131  2.269  2.390  2.445  2.489
2023-05-22  1.276  1.897  2.100  2.124  2.262  2.379  2.442  2.489
2023-05-23  1.224  1.824  2.065  2.117  2.255  2.372  2.438  2.484
2023-05-24  1.271  1.762  2.050  2.113  2.252  2.366  2.438  2.481
2023-05-25  1.578  1.908  2.050  2.111  2.243  2.364  2.436  2.478
2023-05-26  1.438  1.992  2.096  2.108  2.238  2.358  2.434  2.478
2023-05-29  1.370  1.937  2.051  2.104  2.233  2.355  2.425  2.474
