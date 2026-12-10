# get_next_trading_date

<a id="rqdata-API-get_next_trading_date"></a>
<a id="rqdata-API-get_next_trading_date-params"></a>
<a id="rqdata-API-get_next_trading_date-return"></a>
<a id="rqdata-API-get_next_trading_date-example"></a>

模块：通用行情、资产与交易日历。来源：`rqdatac/services/calendar.py` 中的 `get_next_trading_date`（第 88 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
get_next_trading_date(date, n=1, market='cn')
```

返回指定日期之后的第 n 个交易日

默认获取指定日期的国内市场的下一交易日。

## 参数

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

指定日期

**`n`** — `int, optional`

n 代表未来第 n 个交易日。默认为 1，即下一个交易日

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；'hk' - 香港市场

## 返回

datetime.date
交易日期

## 示例

```pycon
>>> get_next_trading_date(date='2016-05-01',n=1)
[datetime.date(2016, 5, 3)]
```
