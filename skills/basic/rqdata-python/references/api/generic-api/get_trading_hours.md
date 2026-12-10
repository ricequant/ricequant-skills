# get_trading_hours

<a id="rqdata-API-get_trading_hours"></a>
<a id="rqdata-API-get_trading_hours-params"></a>
<a id="rqdata-API-get_trading_hours-return"></a>
<a id="rqdata-API-get_trading_hours-example"></a>

模块：通用行情、资产与交易日历。来源：`rqdatac/services/basic.py` 中的 `get_trading_hours`（第 2193 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
get_trading_hours(order_book_id, date=None, expected_fmt='str', frequency='1m', market='cn')
```

默认获取当前点国内市场合约字符串形式的连续竞价交易时间段。

该 API 即将退役，可使用 get_trading_periods

## 参数

**`order_book_id`** — `str`

合约代码

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

指定日期。使用场景，部分合约的当前和历史的连续竞价交易时间段会有不同

**`expected_fmt`** — `str, optional`

期望返回的数据类型, 可选值为 str, time, datetime
'str' -这个函数会返回字符串
'time' - 这个函数会返回 datetime.time 类型
'datetime' - 这个函数会返回 datetime.datetime 类型

**`frequency`** — `str, optional`

频率,默认为 1m, 对应米筐分钟线时间段的起始, 为 tick 时返回交易所给出的交易时间

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；'hk' - 香港市场

## 返回

str
交易时间

## 示例

```pycon
>>> get_trading_hours('000001.XSHE')
'09:31-11:30,13:01-15:00'
```

获取单个合约的交易时间, 指定返回 datetime.time 类型

```pycon
>>> get_trading_hours("000001.XSHE", expected_fmt="time")
```

[[datetime.time(9, 31), datetime.time(11, 30)],
 [datetime.time(13, 1), datetime.time(15, 0)]

获取单个合约在2025-11-13的交易时间, 指定返回 datetime.datetime类型

```pycon
>>> get_trading_hours("A2511", date=20251113, expected_fmt="datetime")
```

[[datetime.datetime(2025, 11, 12, 21, 1),
  datetime.datetime(2025, 11, 12, 23, 0)],
 [datetime.datetime(2025, 11, 13, 9, 1),
  datetime.datetime(2025, 11, 13, 10, 15)],
 [datetime.datetime(2025, 11, 13, 10, 31),
  datetime.datetime(2025, 11, 13, 11, 30)],
 [datetime.datetime(2025, 11, 13, 13, 31),
  datetime.datetime(2025, 11, 13, 15, 0)]]
