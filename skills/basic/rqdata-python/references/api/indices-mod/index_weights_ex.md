# index_weights_ex

<a id="rqdata-API-index_weights_ex"></a>
<a id="rqdata-API-index_weights_ex-list"></a>
<a id="rqdata-API-index_weights_ex-params"></a>
<a id="rqdata-API-index_weights_ex-return"></a>
<a id="rqdata-API-index_weights_ex-example"></a>

模块：指数与场内 ETF。来源：`rqdatac/services/index.py` 中的 `index_weights_ex`（第 375 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
index_weights_ex(order_book_id, date=None, start_date=None, end_date=None, market='cn')
```

获取某一指数的历史构成以及日度权重。

注意：该数据为基于上月月末成分股自算权重，在指数成分股定期调整实施期间 (为公告日次一交易日起至当月最后一个交易日，以中证系列指数为例，调整于每年 6 月和 12 月第二个星期五后的第一个交易日生效)，结合 ETF 申赎清单进行动态权重调整，确保与指数公司的实际调仓操作保持一致。目前仅支持上证 50、沪深 300、中证 A500、中证 500、中证 800、中证 1000、中证 2000、科创 50、中证红利指数。

## 参数

**`order_book_id`** — `str`

指数代码，可传入 order_book_id，目前仅支持上证 50、沪深 300、 中证 500、 中证 800、 中证 1000、中证 2000 指数、科创 50、中证红利。

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

查询日期，默认为当天

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

指定开始日期，不能和 date 同时指定

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

指定结束日期, 需和 start_date 同时指定并且应当不小于开始日期

**`market`** — `str`

地区代码, 如 'cn'

## 返回

pandas.Series
每只股票在指数中的构成权重。

## 示例

获取上证 50 指数在 20160801 的指数权重

```pycon
>>> index_weights_ex('000016.XSHG', '20160801')
order_book_id
600000.XSHG    0.03787
600010.XSHG    0.00761
600016.XSHG    0.06042
600028.XSHG    0.01399
600029.XSHG    0.00799
600030.XSHG    0.03523
600036.XSHG    0.04912
600050.XSHG    0.00985
600104.XSHG    0.02123
600109.XSHG    0.00644
600111.XSHG    0.00795
600518.XSHG    0.01369
600519.XSHG    0.04275
Name: weight, dtype: float64
```
