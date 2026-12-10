# get_trading_periods

<a id="rqdata-API-get_trading_periods"></a>
<a id="rqdata-API-get_trading_periods-params"></a>
<a id="rqdata-API-get_trading_periods-return"></a>
<a id="rqdata-API-get_trading_periods-example"></a>

模块：通用行情、资产与交易日历。来源：`rqdatac/services/basic.py` 中的 `get_trading_periods`（第 2486 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
get_trading_periods(order_book_ids, start_date=None, end_date=None, frequency='1m', market='cn')
```

默认获取当前点国内市场合约字符串形式的连续竞价交易时间段。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，给出单个或多个 order_book_id

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期。不指定 start_date，end_date 默认返回最近三个月的数据

**`frequency`** — `str, optional`

频率,默认为 1m, 对应米筐分钟线时间段的起始, 为 tick 时返回交易所给出的交易时间

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；'hk' - 香港市场

## 返回

pandas.DataFrame
包含交易时间段的 DataFrame

## 示例

获取单个合约一段时间的连续竞价交易时间段

```pycon
>>> get_trading_periods('000001.XSHE',20250901,20250910,'1m')
            trading_hours
order_book_id       date
000001.XSHE 2025-09-01      09:31-11:30,13:01-15:00
            2025-09-02      09:31-11:30,13:01-15:00
            2025-09-03      09:31-11:30,13:01-15:00
            2025-09-04      09:31-11:30,13:01-15:00
            2025-09-05      09:31-11:30,13:01-15:00
            2025-09-08      09:31-11:30,13:01-15:00
            2025-09-09      09:31-11:30,13:01-15:00
```
