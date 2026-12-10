# convertible.get_close_price

<a id="rqdata-API-convertible-get_close_price"></a>
<a id="rqdata-API-convertible-get_close_price-params"></a>
<a id="rqdata-API-convertible-get_close_price-return"></a>
<a id="rqdata-API-convertible-get_close_price-example"></a>

模块：可转债。来源：`rqdatac/services/convertible.py` 中的 `get_close_price`（第 1340 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
convertible.get_close_price(order_book_ids, start_date=None, end_date=None, fields=None, market='cn')
```

查询可转债当日收盘价的全价和净价数据

## 参数

**`order_book_ids`** — `str | list[str]`

可转债合约代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

查询起始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

查询截止日期，start_date ,end_date 不传参数时默认返回最近三个月的数据

**`fields`** — `str | list[str], optional`

查询字段，默认返回所有字段。可选字段：'clean_price', 'dirty_price'

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pd.DataFrame
index 为 (order_book_id, date)

包含以下字段的DataFrame：

- clean_price : float - 可转债当日收盘价净价

- dirty_price : float - 可转债当日收盘价全价

## 示例

获取指定可转债 id 赎回提示性公告数据

```pycon
>>> convertible.get_close_price(['132020.XSHG','132026.XSHG'],start_date='2024-04-30', end_date='2024-04-30')
                         clean_price  dirty_price
order_book_id date
132020.XSHG     2024-04-30   110.673   111.207247
132026.XSHG     2024-04-30   125.525   125.616507
```
