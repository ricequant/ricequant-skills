# get_future_latest_trading_date

<a id="rqdata-API-get_future_latest_trading_date"></a>
<a id="rqdata-API-get_future_latest_trading_date-params"></a>
<a id="rqdata-API-get_future_latest_trading_date-return"></a>
<a id="rqdata-API-get_future_latest_trading_date-example"></a>

模块：通用行情、资产与交易日历。来源：`rqdatac/services/calendar.py` 中的 `get_future_latest_trading_date`（第 187 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
get_future_latest_trading_date(market='cn')
```

获取当天的最近一个期货交易日（从夜盘的集合竞价开始算起，作为新的交易日；若当天为节假日，则返回下一个交易日）

## 参数

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；'hk' - 香港市场

## 返回

datetime.date
交易日期

## 示例

```pycon
>>> get_future_latest_trading_date()
datetime.date(2023, 6, 21)
```
