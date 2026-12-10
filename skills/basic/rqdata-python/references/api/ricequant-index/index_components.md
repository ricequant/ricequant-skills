# index_components

<a id="rqdata-API-index-components"></a>
<a id="rqdata-API-index-components-params"></a>
<a id="rqdata-API-index-components-return"></a>
<a id="rqdata-API-index-components-example"></a>

模块：米筐特色指数 API。来源：`rqdatac/services/index.py` 中的 `index_components`（第 27 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
index_components(order_book_id, date=None, start_date=None, end_date=None, return_create_tm=False, market='cn')
```

获取指数成分

## 参数

**`order_book_id`** — `str`

指数代码，传入 order_book_id，例如'000001.XSHG'

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

查询日期，默认为当天

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

指定开始日期，不能和 date 同时指定

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

指定结束日期, 需和 start_date 同时指定并且应当不小于开始日期

**`return_create_tm`** — `bool`

设置为 True 的时候，传入 date, 返回 tuple, 第一个元素是列表, 第二个元素是入库时间 ;
传入 start_date, end_date, 返回 dict, 其中 key 是日期, value 是 tuple, 其中第一个元素是列表, 第二个元素是入库时间

**`market`** — `str`

默认是中国市场('cn')，目前仅支持中国市场

## 返回

list or dict
构成该指数股票的 order_book_id list

## 示例

获取 000001.XSHG 当前最新的成分股列表

```pycon
>>> index_components('000001.XSHG')
['600000.XSHG',
 '600004.XSHG',
 ...]
```

获取 000001.XSHG 当前最新的成分股列表, 返回入库时间字段

```pycon
>>> index_components('000001.XSHG', return_create_tm=True)
(['600000.XSHG',
 '600004.XSHG',
 ...], Timestamp('2025-11-20 07:22:59'))
```

获取 000300.XSHG 在 2019-07-01 至 2019-07-06 的成分股列表

```pycon
>>> index_components('000300.XSHG',start_date = '20190701',end_date ='20190706')
{datetime.datetime(2019, 7, 1, 0, 0): ['300433.XSHE',
 '601901.XSHG',
 ...
 '300070.XSHE'],
datetime.datetime(2019, 7, 5, 0, 0): ['300433.XSHE',
 '601901.XSHG',
 ...
 '300070.XSHE']}
```

获取 000300.XSHG 在 2019-07-01 至 2019-07-06 的成分股列表, 返回入库时间字段

```pycon
>>> index_components('000300.XSHG',start_date = '20190701',end_date ='20190706', return_create_tm=True)
{datetime.datetime(2019, 7, 1, 0, 0): (['300433.XSHE',
 '601901.XSHG',
 ...
 '300070.XSHE'], Timestamp('2021-03-26 16:39:34')),
datetime.datetime(2019, 7, 5, 0, 0): (['300433.XSHE',
 '601901.XSHG',
 ...
 '300070.XSHE'], Timestamp('2021-03-26 16:39:34'))}
```
