# futures.get_dominant_price

<a id="rqdata-API-futures-get_dominant_price"></a>
<a id="rqdata-API-futures-get_dominant_price-params"></a>
<a id="rqdata-API-futures-get_dominant_price-return"></a>
<a id="rqdata-API-futures-get_dominant_price-example"></a>

模块：期货。来源：`rqdatac/services/future.py` 中的 `get_dominant_price`（第 913 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [Bar/Tick 行情字段](../../market-data-fields.md) · [期货口径](../../futures-conventions.md)

```python
futures.get_dominant_price(underlying_symbols, start_date=None, end_date=None, frequency='1d', fields=None, adjust_type='pre', adjust_method='prev_close_spread', rule=0, rank=1, time_slice=None)
```

获取期货主力连续合约行情数据。

主力连续合约是由不同时期的主力合约拼接而成，在主力合约发生切换时，前后两个合约会存在价差，因而未经平滑处理的主力连续合约有着明显的价格跳空现象。米筐提供类似股票复权形式的平滑方式。

## 参数

**`underlying_symbols`** — `str | list[str]`

期货合约品种，可传入 underlying_symbol, underlying_symbol list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，start_date ,end_date 不传参数时默认返回最近三个月的数据

**`frequency`** — `str, optional`

历史数据的频率。 支持/日/分钟/tick 级别的历史数据，默认为'1d'。1m- 分钟线，1d-日线，分钟可选取不同频率，例如'5m'代表 5 分钟线

**`fields`** — `str | list[str], optional`

查询字段，可选字段见下方返回，默认返回所有字段

**`adjust_type`** — `str, optional`

复权方式，默认为'pre'，
none - 不复权 ，pre -  前复权， post -  后复权，

**`adjust_method`** — `str, optional`

复权方法
'prev_close_spread'：基于主力合约切换前一个交易日收盘价价差进行复权
'open_spread'：基于主力合约切换当日开盘价价差进行复权
'prev_close_ratio'：基于主力合约切换前一个交易日收盘价比例进行复权
'open_ratio'：基于主力合约切换当日开盘价比例进行复权'
默认为'prev_close_spread';
adjust_type 为 None 时，adjust_method 复权方法设置无效

**`rule`** — `int, optional`

主力合约选取规则。
默认 rule=0，当同品种其他合约持仓量在收盘后超过当前主力合约 1.1 倍时，从第二个交易日开始进行主力合约的切换。每个合约只能做一次主力/次主力合约，不会重复出现。针对股指期货，只在当月和次月选择主力合约。
当 rule=1 时，主力/次主力合约的选取只考虑最大/第二大昨仓这个条件。
当 rule=2 时，采用昨日成交量与持仓量同为最大/第二大的合约为当日主力/次主力。
当 rule=3 时，在 rule=0 选取规则上，考虑在最后一个交易日不能成为主力/次主力合约。

**`rank`** — `int, optional`

默认 rank=1
1-主力合约（支持所有期货）
2-次主力合约（支持所有期货；针对股指期货，需满足 **rule=1** 或 **rule=2**）
3-次次主力合约（支持所有期货；针对股指期货，需满足 **rule=1** 或 **rule=2**）

**`time_slice`** — `str | datetime.time, optional`

开始、结束时间段。默认返回当天所有数据。

## 返回

pandas.DataFrame | None
日线以 (underlying_symbol, date) 为索引；分钟线、tick 以 (underlying_symbol, datetime) 为索引。
无数据时返回 None。dominant_id 为对应时点实际主力合约代码。
字段沿用期货 bar/tick 定义；复权时 total_turnover 置为 0，价格调整方式见 adjust_type、adjust_method。
字段含义、类型及适用范围参见[Bar/Tick 行情字段](../../market-data-fields.md)。

## 示例

获取期货主力连续合约前复权日线行情

```pycon
>>> futures.get_dominant_price(underlying_symbols='IF',start_date=20210901,end_date=20210902,frequency='1d',fields=None,adjust_type='pre', adjust_method='prev_close_spread')
                                settlement      volume          limit_down  open    open_interest   total_turnover  limit_up        close   low     prev_settlement high
underlying_symbol   date
IF                  2021-09-01      4855.0          130017.0        4290.2          4767.2          143730.0        0       5243.4          4856.4  4737.2  4766.8          4898.6
                    2021-09-02      4854.0          73853.0         4369.6          4855.0          128436.0        0       5340.4          4854.2  4830.2  4855.0          4879.0
```
