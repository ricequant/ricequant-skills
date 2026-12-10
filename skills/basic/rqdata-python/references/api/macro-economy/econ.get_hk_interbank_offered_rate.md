# econ.get_hk_interbank_offered_rate

<a id="rqdata-API-econ-get_hk_interbank_offered_rate"></a>
<a id="rqdata-API-econ-get_hk_interbank_offered_rate-param"></a>
<a id="rqdata-API-econ-get_hk_interbank_offered_rate-return"></a>
<a id="rqdata-API-econ-get_hk_interbank_offered_rate-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `get_hk_interbank_offered_rate`（第 1514 行）。

```python
econ.get_hk_interbank_offered_rate(start_date=None, end_date=None, tenor=None, source='Hibor')
```

获取银行同业拆借利率数据

## 参数

**`start_date`** — `str | int | datetime.datetime | None`

开始日期，如 '2017-01-01' 或 20170101 或 datetime.datetime(2017, 1, 1)

**`end_date`** — `str | int | datetime.datetime | None`

结束日期，如 '2017-01-01' 或 20170101 或 datetime.datetime(2017, 1, 1)

**`tenor`** — `list[str] | None`

需要返回的期限，默认返回全部。可选包括：
'ON', '1W', '2W', '1M', '2M', '3M', '6M', '1Y'

**`source`** — `str`

数据来源，默认是 Hibor。可选包括：
Hibor - 香港银行同业拆借利率
CNH Hibor - 离岸人民币香港银行同业拆借利率

## 返回

pandas.DataFrame
index为date，columns为期限，value为对应期限的值。

- ON : float, 隔夜利率，单位为百分比。

- 1W : float, 1 周利率，单位为百分比。

- 2W : float, 2 周利率，单位为百分比。

- 1M : float, 1 个月利率，单位为百分比。

- 2M : float, 2 个月利率，单位为百分比。

- 3M : float, 3 个月利率，单位为百分比。

- 6M : float, 6 个月利率，单位为百分比。

- 1Y : float, 1 年利率，单位为百分比。

## 示例

获取 20260801~20260810 Hibor 利率

```pycon
>>> econ.get_hk_interbank_offered_rate(20260801, 20260810)
                 ON       1W       2W       1M    2M       3M       6M       1Y
date
2026-08-03  2.35405  2.41607  2.51464  2.65589  2.83  2.91399  3.17607  3.53000
2026-08-04  2.35262  2.44024  2.49381  2.62679  2.80  2.90000  3.17679  3.51423
2026-08-05  2.35262  2.41750  2.50566  2.62750  2.80  2.90000  3.17679  3.50000
2026-08-06  2.32536  2.41607  2.50375  2.62702  2.80  2.90000  3.17679  3.50000
2026-08-07  2.28982  2.38833  2.48000  2.61327  2.80  2.90000  3.17679  3.50000
2026-08-10  2.24976  2.38196  2.47536  2.61327  2.80  2.90000  3.17679  3.50000
```
