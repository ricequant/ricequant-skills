# get_latest_trading_date

<a id="rqdata-API-get_latest_trading_date"></a>
<a id="rqdata-API-get_latest_trading_date-params"></a>
<a id="qqdata-API-get_latest_trading_date-return"></a>
<a id="rqdata-API-get_latest_trading_date-example"></a>

模块：通用行情、资产与交易日历。来源：`rqdatac/services/calendar.py` 中的 `get_latest_trading_date`（第 162 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
get_latest_trading_date(market='cn')
```

获取最近一个交易日（若当天为交易日，则返回当天；若当天为节假日，则返回上一个交易日）

## 参数

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；'hk' - 香港市场

## 返回

datetime.date
交易日期

## 示例

```pycon
>>> get_latest_trading_date()
datetime.date(2019, 11, 22)
```
