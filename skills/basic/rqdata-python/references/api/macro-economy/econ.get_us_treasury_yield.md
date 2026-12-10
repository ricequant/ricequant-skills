# econ.get_us_treasury_yield

<a id="rqdata-API-econ-get_us_treasury_yield"></a>
<a id="rqdata-API-econ-get_us_treasury_yield-param"></a>
<a id="rqdata-API-econ-get_us_treasury_yield-return"></a>
<a id="rqdata-API-econ-get_us_treasury_yield-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `get_us_treasury_yield`（第 545 行）。

```python
econ.get_us_treasury_yield(start_date=None, end_date=None, tenor=None)
```

获取美国国债收益率数据

## 参数

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`tenor`** — `str | list[str], optional`

久期字段，默认返回全部。可选字段：1M, 3M, 6M, 1Y, 2Y, 3Y, 5Y, 7Y, 10Y, 20Y, 30Y

## 返回

pandas.DataFrame
index为date，columns为久期，value为对应收益率。

## 示例

```pycon
>>> econ.get_us_treasury_yield("2026-06-01", "2026-06-15", ["2Y", "10Y", "30Y"])
              2Y   10Y   30Y
date
2026-06-08  4.15  4.56  5.03
2026-06-09  4.13  4.53  5.01
```
