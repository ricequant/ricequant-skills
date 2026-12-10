# get_ticks

<a id="rqdata-API-get_ticks"></a>
<a id="rqdata-API-get_ticks-params"></a>
<a id="rqdata-API-get-ticks-return"></a>
<a id="rqdata-API-get_ticks-example"></a>

模块：通用行情、资产与交易日历。来源：`rqdatac/services/live.py` 中的 `get_ticks`（第 336 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [Bar/Tick 行情字段](../../market-data-fields.md)

```python
get_ticks(order_book_id, start_date=None, end_date=None, market='cn')
```

获取当日给定合约的 level1 快照行情，无法获取历史，获取历史请使用 get_price

查询时间在交易日 T 日 7.30 pm 之前，返回 T 日的 tick 数据，查询时点在 7.30pm 之后，返回交易日 T+1 日的 tick 数据。

## 参数

**`order_book_id`** — `str`

合约代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，目前只支持查询当日

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，目前只支持查询当日

**`market`** — `str, optional`

默认是中国市场('cn')

## 返回

pandas.DataFrame | None
以 (order_book_id, datetime) 为索引，datetime 为交易所时间戳；无数据时返回 None。
返回当日 tick 快照，字段随资产类型变化。
字段含义、类型及适用范围参见[Bar/Tick 行情字段](../../market-data-fields.md)。

## 示例

获取 000001.XSHE 当日 tick 数据

```pycon
>>> df=get_ticks('000001.XSHE')
```

```pycon
>>> df.head(1)
                      open last high low iopv prev_iopv limit_up limit_down prev_close volume ... a1_v a2_v a3_v a4_v a5_v b1_v b2_v b3_v b4_v b5_v
order_book_id datetime
000001.XSHE 2021-07-23 09:15:00 0.0 20.38 0.0 0.0 NaN NaN 22.42 18.34 20.38 0.0 ... 8700.0 11300.0 0.0 0.0 0.0 8700.0 0.0 0.0 0.0 0.0
```
