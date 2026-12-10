# get_open_auction_info

<a id="rqdata-API-get_open_auction_info"></a>
<a id="rqdata-API-get_open_auction_info-params"></a>
<a id="rqdata-API-get_open_auction_info-return"></a>
<a id="rqdata-API-get_open_auction_info-example"></a>

模块：通用行情、资产与交易日历。来源：`rqdatac/services/get_capital_flow.py` 中的 `get_open_auction_info`（第 443 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [Bar/Tick 行情字段](../../market-data-fields.md)

```python
get_open_auction_info(order_book_ids, start_date=None, end_date=None, fields=None, market='cn')
```

获取盘前集合竞价结束，交易所撮合后的 level 1 快照

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可输入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期。如不指定日期，则默认为取当天

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期。如不指定日期，则默认为返回所填开始日期当天

**`fields`** — `str | list[str], optional`

字段名称，默认返回全部字段

**`market`** — `str, optional`

默认是中国市场('cn')

## 返回

pandas.DataFrame | None
以 (order_book_id, datetime) 为索引，返回盘前集合竞价结束后撮合的 tick 快照；无数据时返回 None。
具体列随资产类型变化，包含价格、成交量及盘口字段。
字段含义、类型及适用范围参见[Bar/Tick 行情字段](../../market-data-fields.md)。

## 示例

获取单一合约集合竞价数据

```pycon
>>> get_open_auction_info('000001.XSHE','20190102','20190105')
                                open   last   high    low  limit_up  ...      b1_v     b2_v      b3_v     b4_v     b5_v
order_book_id datetime                                                   ...
000001.XSHE   2019-01-02 09:25:03   9.39   9.39   9.39   9.39     10.32  ...  183300.0  79600.0   65100.0  67700.0  43700.0
              2019-01-03 09:25:03   9.18   9.18   9.18   9.18     10.11  ...   37230.0  76700.0  157700.0  73400.0  22000.0
              2019-01-04 09:25:03   9.24   9.24   9.24   9.24     10.21  ...   56500.0  34200.0   41600.0  80200.0  42500.0
```

获取合约列表集合竞价数据

```pycon
>>> get_open_auction_info(['000001.XSHE','000002.XSHE'],'20190102','20190105')
                                open   last   high    low  limit_up  limit_down  ...      a5_v      b1_v     b2_v      b3_v     b4_v     b5_v
order_book_id datetime                                                               ...
000001.XSHE   2019-01-02 09:25:03   9.39   9.39   9.39   9.39     10.32        8.44  ...   17800.0  183300.0  79600.0   65100.0  67700.0  43700.0
              2019-01-03 09:25:03   9.18   9.18   9.18   9.18     10.11        8.27  ...   16200.0   37230.0  76700.0  157700.0  73400.0  22000.0
              2019-01-04 09:25:03   9.24   9.24   9.24   9.24     10.21        8.35  ...  210900.0   56500.0  34200.0   41600.0  80200.0  42500.0
000002.XSHE   2019-01-02 09:25:03  23.83  23.83  23.83  23.83     26.20       21.44  ...    8593.0   35381.0  58700.0    1100.0   4800.0    100.0
              2019-01-03 09:25:03  23.79  23.79  23.79  23.79     26.29       21.51  ...    4708.0    5400.0   2400.0   13100.0  17600.0    700.0
              2019-01-04 09:25:03  23.91  23.91  23.91  23.91     26.48       21.66  ...     400.0    1800.0    200.0    5000.0   3000.0    100.0
```
