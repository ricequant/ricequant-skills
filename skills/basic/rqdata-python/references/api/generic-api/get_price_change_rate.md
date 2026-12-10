# get_price_change_rate

<a id="rqdata-API-get_price_change_rate"></a>
<a id="rqdata-API-get_price_change_rate-params"></a>
<a id="rqdata-API-get_price_change_rate-return"></a>
<a id="rqdata-API-get_price_change_rate-example"></a>

模块：通用行情、资产与交易日历。来源：`rqdatac/services/market_data.py` 中的 `get_price_change_rate`（第 535 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
get_price_change_rate(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取指定标的的历史涨跌幅（基于后复权价格计算）

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可输入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，不传入 start_date ,end_date 则 默认返回最近三个月的数据

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame | None
以 date 为行索引，以 order_book_id 为列，各列为对应标的的日涨跌幅（小数形式）。
单个标的也返回 DataFrame；无数据时返回 None。

## 示例

获取平安银行以及沪深 300 指数一段时间的涨跌幅情况。

```pycon
>>> get_price_change_rate(['000001.XSHE', '000300.XSHG'], '20150801', '20150807')
order_book_id 000001.XSHE 000300.XSHG
date
2015-08-03 0.037217 0.003285
2015-08-04 0.003120 0.031056
2015-08-05 -0.020995 -0.020581
2015-08-06 -0.004766 -0.009064
2015-08-07 0.006385 0.019597
```
