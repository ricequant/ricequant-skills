# get_live_ticks

<a id="rqdata-API-get_live_ticks"></a>
<a id="rqdata-API-get_live_ticks-params"></a>
<a id="rqdata-API-get_live_ticks-return"></a>
<a id="rqdata-API-get_live_ticks-example"></a>

模块：通用行情、资产与交易日历。来源：`rqdatac/services/live.py` 中的 `get_live_ticks`（第 529 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [Bar/Tick 行情字段](../../market-data-fields.md)

```python
get_live_ticks(order_book_ids, start_dt=None, end_dt=None, fields=None, market='cn')
```

获取当前交易日的股票、期货、期权、ETF、常见指数和上金所现货等合约的 level1 快照行情，无法获取历史。

start_dt 和 end_dt 需同时传入或同时不传入，当不传入 start_dt,end_dt 参数时，查询时间在交易日 T 日 7.30 pm 之前，返回 T 日的 tick 数据，查询时点在 7.30pm 之后，返回交易日 T+1 日的 tick 数据

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可输入 order_book_id, order_book_id list

**`start_dt`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始时间，采用自然日时间戳，细化到秒

**`end_dt`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束时间，采用自然日时间戳，细化到秒

**`fields`** — `str | list[str], optional`

字段名称

**`market`** — `str, optional`

默认是中国市场('cn')

## 返回

pandas.DataFrame | None
以 (order_book_id, datetime) 为索引，datetime 为交易所时间戳；无数据时返回 None。
按自然日时间戳截取当日 tick；期货、期权还可能包含 update_time。
字段含义、类型及适用范围参见[Bar/Tick 行情字段](../../market-data-fields.md)。

## 示例

获取期权合约 2020 年 3 月 9 日 9 时 40 分 00 秒-2020 年 3 月 9 日 9 时 40 分 02 秒之间的 tick 数据

```pycon
>>> get_live_ticks(order_book_ids=['10002726'],start_dt='20210309094000',end_dt='20210309094002')
                              trading_date update_time open last high low limit_up limit_down prev_settlement prev_close ... a1_v a2_v a3_v a4_v a5_v b1_v b2_v b3_v b4_v b5_v
order_book_id datetime
10002726 2021-03-09 09:40:00.020 NaT NaT 0.6173 0.6039 0.6173 0.6033 0.9624 0.2502 0.6063 0.6072 ... 10 2 30 10 10 30 10 10 10 10
            2021-03-09 09:40:00.540 NaT NaT 0.6173 0.6039 0.6173 0.6033 0.9624 0.2502 0.6063 0.6072 ... 10 1 22 10 10 20 10 10 10 10
            2021-03-09 09:40:01.030 NaT NaT 0.6173 0.6039 0.6173 0.6033 0.9624 0.2502 0.6063 0.6072 ... 8 20 2 10 10 20 10 10 10 10
            2021-03-09 09:40:01.540 NaT NaT 0.6173 0.6039 0.6173 0.6033 0.9624 0.2502 0.6063 0.6072 ... 10 1 20 2 10 30 10 10 10 10
```

获取股票合约当日 2020 年 9 月 18 日 9 时 15 分 00 秒-2020 年 9 月 18 日 9 时 15 分 30 秒之间的 tick 数据

```pycon
>>> get_live_ticks(order_book_ids=['000001.XSHE','000006.XSHE'],start_dt='20200918091500',end_dt='20200918091530')
                    open last high low iopv prev_iopv limit_up limit_down prev_close volume ... a1_v a2_v a3_v a4_v a5_v b1_v b2_v b3_v b4_v b5_v
order_book_id datetime
000001.XSHE 2020-09-18 09:15:00 0 15.57 0 0 NaN NaN 17.13 14.01 15.57 0 ... 900 0 0 0 0 900 2500 0 0 0
            2020-09-18 09:15:09 0 15.57 0 0 NaN NaN 17.13 14.01 15.57 0 ... 53500 2700 0 0 0 53500 0 0 0 0
            2020-09-18 09:15:18 0 15.57 0 0 NaN NaN 17.13 14.01 15.57 0 ... 53600 2700 0 0 0 53600 0 0 0 0
            2020-09-18 09:15:27 0 15.57 0 0 NaN NaN 17.13 14.01 15.57 0 ... 53500 2800 0 0 0 53500 0 0 0 0
000006.XSHE 2020-09-18 09:15:00 0 5.88 0 0 NaN NaN 6.47 5.29 5.88 0 ... 0 0 0 0 0 0 0 0 0 0
            2020-09-18 09:15:09 0 5.88 0 0 NaN NaN 6.47 5.29 5.88 0 ... 2800 0 0 0 0 2800 9400 0 0 0
            2020-09-18 09:15:18 0 5.88 0 0 NaN NaN 6.47 5.29 5.88 0 ... 2900 0 0 0 0 2900 9300 0 0 0
```
