# get_vwap

<a id="rqdata-API-get_vwap"></a>
<a id="rqdata-API-get_vwap-params"></a>
<a id="rqdata-API-get_vwap-return"></a>
<a id="rqdata-API-get_vwap-example"></a>

模块：通用行情、资产与交易日历。来源：`rqdatac/services/get_price.py` 中的 `get_vwap`（第 743 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
get_vwap(order_book_ids, start_date=None, end_date=None, frequency='1d')
```

获取日度成交量加权平均价格

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`frequency`** — `str, optional`

历史数据的频率。 默认为'1d'。
1m - 分钟级别
1d - 日级别
分钟可选取不同频率，例如'5m'代表 5 分线

## 返回

Series
vwap

## 示例

获取 000001.XSHE 在 2024-01-01~02-01 的日级别 vwap 数据

```pycon
>>> rqdatac.get_vwap('000001.XSHE',20240101,20240201)
order_book_id  date
000001.XSHE    2024-01-02    9.286718
               2024-01-03    9.182990
               2024-01-04    9.112191
               2024-01-05    9.302265
               2024-01-08    9.178084
               2024-01-09    9.140973
               2024-01-10    9.128256
               2024-01-11    9.135580
               2024-01-12    9.203141
               2024-01-15    9.205756
               2024-01-16    9.277993
               2024-01-17    9.314772
               2024-01-18    9.103892
               2024-01-19    9.148154
               2024-01-22    9.174462
               2024-01-23    9.078450
               2024-01-24    9.209698
               2024-01-25    9.422591
               2024-01-26    9.562171
               2024-01-29    9.730338
               2024-01-30    9.594930
               2024-01-31    9.481586
               2024-02-01    9.414571
Name: 000001.XSHE, dtype: float64
```

获取 IF2403 在 2024-02-01 的 1m 级别 vwap 数据

```pycon
>>> rqdatac.get_vwap('IF2403',20240201,20240201,'1m')
order_book_id  datetime
IF2403         2024-02-01 09:31:00    3201.224586
               2024-02-01 09:32:00    3196.929688
               2024-02-01 09:33:00    3200.511346
               2024-02-01 09:34:00    3201.722967
               2024-02-01 09:35:00    3203.796373
                                         ...
               2024-02-01 14:56:00    3210.391429
               2024-02-01 14:57:00    3209.169421
               2024-02-01 14:58:00    3208.998773
               2024-02-01 14:59:00    3208.252893
               2024-02-01 15:00:00    3207.797403
Name: IF2403, Length: 240, dtype: float64
```
