# futures.get_exchange_daily

<a id="rqdata-API-futures-get_exchange_daily"></a>
<a id="rqdata-API-futures-get_exchange_daily-params"></a>
<a id="rqdata-API-futures-get_exchange_daily-return"></a>
<a id="rqdata-API-futures-get_exchange_daily-example"></a>

模块：期货。来源：`rqdatac/services/future.py` 中的 `get_exchange_daily`（第 1326 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [Bar/Tick 行情字段](../../market-data-fields.md) · [期货口径](../../futures-conventions.md)

```python
futures.get_exchange_daily(order_book_ids, start_date=None, end_date=None, fields=None, market='cn')
```

获取期货交易所日线数据。

## 参数

**`order_book_ids`** — `str | list[str]`

可输入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，start_date ,end_date 不传参数时默认返回最近三个月的数据

**`fields`** — `str | list[str], optional`

查询字段，可选字段见下方返回，默认返回所有字段

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场

## 返回

pandas.DataFrame | None
以 (order_book_id, date) 为索引，返回期货交易所日线数据；无数据时返回 None。
数据列为 open、close、high、low、total_turnover、volume、settlement、prev_settlement、open_interest。
字段含义、类型及适用范围参见[Bar/Tick 行情字段](../../market-data-fields.md)。

## 示例

```pycon
>>> futures.get_exchange_daily('A2409', start_date='20240801', end_date='20240816', market='cn')
                                  open   close    high     low  total_turnover    volume  settlement  prev_settlement  open_interest
order_book_id date
A2409         2024-08-01  4549.0  4576.0  4581.0  4530.0    5.480035e+09  120316.0      4554.0           4543.0       102030.0
              2024-08-02  4580.0  4614.0  4634.0  4573.0    6.643340e+09  144204.0      4606.0           4554.0       104363.0
              2024-08-05  4617.0  4590.0  4628.0  4582.0    4.818868e+09  104612.0      4606.0           4606.0       100831.0
              2024-08-06  4584.0  4586.0  4602.0  4560.0    4.223373e+09   92163.0      4582.0           4606.0        90101.0
              2024-08-07  4586.0  4582.0  4601.0  4569.0    3.611244e+09   78789.0      4583.0           4582.0        85198.0
              2024-08-08  4572.0  4585.0  4593.0  4569.0    2.368785e+09   51666.0      4584.0           4583.0        79301.0
              2024-08-09  4584.0  4575.0  4598.0  4553.0    4.023708e+09   87879.0      4578.0           4584.0        73742.0
              2024-08-12  4575.0  4559.0  4578.0  4553.0    2.552710e+09   55909.0      4565.0           4578.0        67254.0
              2024-08-13  4559.0  4540.0  4565.0  4536.0    2.781623e+09   61125.0      4550.0           4565.0        62705.0
              2024-08-14  4538.0  4513.0  4551.0  4500.0    3.146009e+09   69587.0      4520.0           4550.0        54827.0
              2024-08-15  4520.0  4487.0  4536.0  4482.0    2.088194e+05   46333.0      4506.0           4520.0        49281.0
              2024-08-16  4488.0  4464.0  4507.0  4449.0    1.966178e+05   43952.0      4473.0           4506.0        38939.0
```
