# get_price

<a id="rqdata-API-get_price_hk_function"></a>
<a id="rqdata-API-get_price_hk-params"></a>
<a id="rqdata-API-get_price_hk-return"></a>
<a id="rqdata-API-get_price_hk-example"></a>

模块：港股。来源：`rqdatac/services/get_price.py` 中的 `get_price`（第 47 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [Bar/Tick 行情字段](../../market-data-fields.md)

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
get_price(order_book_ids, start_date=None, end_date=None, frequency='1d', fields=None, adjust_type='pre', skip_suspended=False, time_slice=None, market='cn', **kwargs)
```

获取指定合约或合约列表的行情数据（包含起止日期，周线、日线、分钟线和tick）。

目前支持中国市场的股票、期货、期权、ETF、常见指数和上金所现货的行情数据，如黄金、铂金和白银产品。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`frequency`** — `str, optional`

历史数据的频率。 现在支持周/日/分钟/tick 级别的历史数据，默认为'1d'。
1m - 分钟线
1d - 日线
1w - 周线，只支持'1w'
日线和分钟可选取不同频率，例如'5m'代表 5 分钟线。

**`fields`** — `str | list[str], optional`

字段名称

**`adjust_type`** — `str, optional`

权息修复方案，仅对股票和 ETF 有效，默认为'pre'。
不复权 - 'none'，
前复权 - 'pre'，后复权 - 'post'，
前复权 - 'pre_volume', 后复权 - 'post_volume'
两组前后复权方式仅 volume 字段处理不同，其他字段相同。其中'pre'、'post'中的 volume 采用拆分因子调整；'pre_volume'、'post_volume'中的 volume 采用复权因子调整。

**`skip_suspended`** — `bool, optional`

是否跳过停牌数据。默认为 False，不跳过，用停牌前数据进行补齐。True 则为跳过停牌期。

**`time_slice`** — `str | datetime.time, optional`

开始、结束时间段。默认返回当天所有数据。
支持分钟 / tick 级别的切分，详见下方范例。

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；'hk' - 香港市场

## 返回

pandas.DataFrame | None
日线、周线以 (order_book_id, date) 为索引；分钟线、tick 以 (order_book_id, datetime) 为索引。
date 为行情日期，datetime 为交易所时间戳，均为 pandas.Timestamp。
单个或多个合约、字段均返回 DataFrame；无数据时返回 None。
字段含义、类型及适用范围参见[Bar/Tick 行情字段](../../market-data-fields.md)。

## 示例

获取单一股票历史日线行情:

```pycon
>>> get_price('000001.XSHE', start_date='2015-04-01', end_date='2015-04-12', fields='close',frequency='1m')
                                    close
order_book_id  datetime
000001.XSHE  2015-04-01 09:31:00  10.3985
              2015-04-01 09:32:00  10.3721
              2015-04-01 09:33:00  10.3655
```

获取股票列表历史 tick 行情:

```pycon
>>> get_price(['000001.XSHE', '000002.XSHE'], start_date='2019-04-01', end_date='2019-04-01',frequency='tick')
                                  trading_date   open   last   high    low  prev_close       volume  ...      a5_v       b1_v      b2_v      b3_v      b4_v      b5_v  change_rate
order_book_id datetime                                                                               ...
000002.XSHE   2019-04-01 09:15:00   2019-04-01   0.00  30.72   0.00   0.00       30.72          0.0  ...       0.0     1100.0       0.0       0.0       0.0       0.0     0.000000
              2019-04-01 09:15:09   2019-04-01   0.00  30.72   0.00   0.00       30.72          0.0  ...       0.0   158400.0       0.0       0.0       0.0       0.0     0.000000
              2019-04-01 09:15:18   2019-04-01   0.00  30.72   0.00   0.00       30.72          0.0  ...       0.0   164300.0       0.0       0.0       0.0       0.0     0.000000
···
000001.XSHE   2019-04-01 14:56:33   2019-04-01  12.83  13.19  13.55  12.83       12.82  192947985.0  ...  574800.0   201700.0  605367.0  107200.0  180800.0  254236.0     0.028861
              2019-04-01 14:56:36   2019-04-01  12.83  13.19  13.55  12.83       12.82  192963385.0  ...  574800.0   219000.0  605367.0  106400.0  180800.0  254336.0     0.028861
              2019-04-01 14:56:39   2019-04-01  12.83  13.19  13.55  12.83       12.82  192979885.0  ...  574800.0   236200.0  605367.0  106400.0  180800.0  254236.0     0.028861
```

获取单一期货 20220512 - 20220513 每个交易日夜盘 23:55 至日盘 09:05 的历史分钟行情

```pycon
>>> get_price('AG2209', start_date='20220512', end_date='20220513',frequency='1m',time_slice=('23:55', '09:05'))
                                  trading_date     low   close  volume    high  open_interest  total_turnover    open
order_book_id datetime
AG2209        2022-05-11 23:55:00   2022-05-12  4794.0  4795.0    25.0  4796.0        37996.0       1797975.0  4796.0
              2022-05-11 23:56:00   2022-05-12  4795.0  4795.0     2.0  4795.0        37996.0        143850.0  4795.0
              2022-05-11 23:57:00   2022-05-12  4795.0  4795.0     0.0  4795.0        37996.0             0.0  4795.0
              2022-05-11 23:58:00   2022-05-12  4792.0  4792.0    46.0  4795.0        38020.0       3307065.0  4795.0
              2022-05-11 23:59:00   2022-05-12  4792.0  4794.0    58.0  4794.0        37998.0       4169835.0  4792.0
...                                        ...     ...     ...     ...     ...            ...             ...     ...
              2022-05-13 09:01:00   2022-05-13  4656.0  4664.0   350.0  4666.0        40266.0      24478875.0  4656.0
              2022-05-13 09:02:00   2022-05-13  4659.0  4660.0   134.0  4665.0        40297.0       9368910.0  4664.0
```

获取单一股票不复权的历史周线行情:

```pycon
>>> get_price('000001.XSHE',start_date='2015-04-01', end_date='2015-04-12',frequency='1w',adjust_type='none')
  total_turnover low open close volume num_trades high
order_book_id date
000001.XSHE 2015-04-10 2.281686e+10 16.15 16.15 19.8 1.284539e+09 554132.0 19.8
```
