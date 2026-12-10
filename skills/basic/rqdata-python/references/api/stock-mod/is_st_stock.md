# is_st_stock

<a id="rqdata-API-is_st_stock"></a>
<a id="rqdata-API-is_st_stock-params"></a>
<a id="rqdata-API-is_st_stock-return"></a>
<a id="rqdata-API-is_st_stock-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/stock_status.py` 中的 `is_st_stock`（第 173 行）。

```python
is_st_stock(order_book_ids, start_date=None, end_date=None, market='cn')
```

判断一只或多只股票在一段时间（包含起止日期）内是否为 ST 股。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，默认为股票上市日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，默认为当前日期，如果股票已经退市，则为退市日期

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
查询时间段内是否为 ST 股的查询结果

## 示例

```pycon
>>> is_st_stock("002336.XSHE", "20160411", "20160510")
         002336.XSHE
2016-04-11 False
2016-04-12 False
...
2016-05-09 True
2016-05-10 True
```

```pycon
>>> is_st_stock(["002336.XSHE", "000001.XSHE"], "2016-04-11", "2016-05-10")
   002336.XSHE 000001.XSHE
2016-04-11 False False
2016-04-12 False False
...
2016-05-09 True False
2016-05-10 True False
```
