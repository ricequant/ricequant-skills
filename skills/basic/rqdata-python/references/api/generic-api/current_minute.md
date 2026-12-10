# current_minute

<a id="rqdata-API-current_minute"></a>
<a id="rqdata-API-current_minute-params"></a>
<a id="rqdata-API-current_minute-return"></a>
<a id="rqdata-API-current_minute-example"></a>

模块：通用行情、资产与交易日历。来源：`rqdatac/services/live.py` 中的 `current_minute`（第 437 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [Bar/Tick 行情字段](../../market-data-fields.md)

```python
current_minute(order_book_ids, skip_suspended=False, fields=None, market='cn')
```

获取给定合约当日最新的1分钟 k 线

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可输入 order_book_id, order_book_id list

**`skip_suspended`** — `bool, optional`

是否跳过停牌，默认不跳过

**`fields`** — `list, optional`

可挑选返回的字段。默认返回所有

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame | None
以 (order_book_id, datetime) 为索引，返回最新一分钟的 bar；无数据时返回 None。
成交量、成交额为该分钟区间值，成交额字段名为 total_turnover。
字段含义、类型及适用范围参见[Bar/Tick 行情字段](../../market-data-fields.md)。

## 示例

获取平安银行和浦发银行最近的分钟数据

```pycon
>>> current_minute(["000001.XSHE","600000.XSHG"])
                                open   high    low  close    volume  total_turnover  num_trades
order_book_id datetime
000001.XSHE   2025-11-13 09:34:00  11.70  11.70  11.68  11.68  517900.0       6053801.0         321
600000.XSHG   2025-11-13 09:34:00  11.69  11.69  11.67  11.68  740300.0       8646459.0         463
```

获取交易所期权 10009217 和 10009221 最近的分钟数据

```pycon
>>> current_minute(order_book_ids=['10009217','10009221'])
                               trading_date    open    high     low   close  volume  total_turnover  open_interest
order_book_id datetime
10009217      2025-11-13 09:35:00      20251113  0.6999  0.6999  0.6999  0.6999       0             0.0           1342
10009221      2025-11-13 09:35:00      20251113  0.4948  0.4948  0.4948  0.4948       0             0.0           1654
```
