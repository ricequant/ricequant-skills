# get_trading_dates

<a id="rqdata-API-get_trading_dates"></a>
<a id="rqdata-API-get_trading_dates-params"></a>
<a id="rqdata-API-get_trading_dates-return"></a>
<a id="rqdata-API-get_trading_dates-example"></a>

模块：通用行情、资产与交易日历。来源：`rqdatac/services/calendar.py` 中的 `get_trading_dates`（第 53 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
get_trading_dates(start_date, end_date, market='cn')
```

获取某个国家市场的交易日列表（起止日期加入判断）。

## 参数

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

结束日期

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；'hk' - 香港市场

## 返回

list[datetime.date]
交易日期列表

## 示例

```pycon
>>> get_trading_dates(start_date='20160505', end_date='20160505')
[datetime.date(2016, 5, 5)]
```
