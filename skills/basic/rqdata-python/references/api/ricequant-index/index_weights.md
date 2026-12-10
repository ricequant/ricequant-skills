# index_weights

<a id="rqdata-API-index-weights"></a>
<a id="rqdata-API-index_weights-params"></a>
<a id="rqdata-API-index_weights-return"></a>
<a id="rqdata-API-index_weights-example"></a>

模块：米筐特色指数 API。来源：`rqdatac/services/index.py` 中的 `index_weights`（第 163 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
index_weights(order_book_id, date=None, start_date=None, end_date=None, market='cn')
```

获取某一指数的历史构成以及权重。

注意，该数据为月度更新。

## 参数

**`order_book_id`** — `str`

指数代码，可传入 order_book_id，例如'000001.XSHG'或'沪深 300'。目前所支持的指数列表可以参考指数数据表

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

获取上证 50 指数在距离 20160801 最近的一次指数构成结果

```pycon
>>> index_weights('000016.XSHG', '20160801')
Order_book_id
600000.XSHG    0.03750
600010.XSHG    0.00761
600016.XSHG    0.05981
600028.XSHG    0.01391
600029.XSHG    0.00822
600030.XSHG    0.03526
600036.XSHG    0.04889
600050.XSHG    0.00998
600104.XSHG    0.02122
Name: weight, dtype: float64
```

获取上证 50 指数在 20160801 到 20160810 的指数构成结果

```pycon
>>> index_weights('000016.XSHG', start_date='20160801', end_date='20160810')
                           weight
date       order_book_id
2016-08-01 600000.XSHG    0.03750
           600010.XSHG    0.00761
           600016.XSHG    0.05981
           600028.XSHG    0.01391
           600029.XSHG    0.00822
...                           ...
2016-08-10 601919.XSHG    0.00544
           601985.XSHG    0.00872
           601988.XSHG    0.01944
           601989.XSHG    0.01681
           601998.XSHG    0.00507
```
