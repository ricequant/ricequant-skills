# get_previous_trading_date

<a id="rqdata-API-get_previous_trading_date"></a>
<a id="rqdata-API-get_previous_trading_date-params"></a>
<a id="rqdata-API-get_previous_trading_date-return"></a>
<a id="rqdata-API-get_previous_trading_date-example"></a>

模块：通用行情、资产与交易日历。来源：`rqdatac/services/calendar.py` 中的 `get_previous_trading_date`（第 126 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
get_previous_trading_date(date, n=1, market='cn')
```

返回指定日期之前的第 n 个交易日

默认获取指定日期的上一交易日。

## 参数

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

指定日期

**`n`** — `int, optional`

n 代表往前第 n 个交易日。默认为 1，即前一个交易日

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；'hk' - 香港市场

## 返回

datetime.date
交易日期

## 示例

```pycon
>>> get_previous_trading_date('20160502',n=1)
[datetime.date(2016, 4, 29)]
```
