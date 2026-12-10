# convertible.get_conversion_price

<a id="rqdata-API-convertible-get_conversion_price"></a>
<a id="rqdata-API-convertible-get_conversion_price-params"></a>
<a id="rqdata-API-convertible-get_conversion_price-return"></a>
<a id="rqdata-API-convertible-get_conversion_price-example-params"></a>

模块：可转债。来源：`rqdatac/services/convertible.py` 中的 `get_conversion_price`（第 531 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
convertible.get_conversion_price(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取可转债合约一段时期的转股价变动。信息来源为交易所的可转债转股统计公告

## 参数

**`order_book_ids`** — `str | list[str]`

可转债合约代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

开始日期，默认为初始的信息发布日

**`end_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

结束日期，默认为当前日期

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pd.DataFrame
索引为 (order_book_id, info_date)。

包含以下字段：

- conversion_price : float - 本次转股价

- effective_date : pd.Timestamp - 转股价截止日期

## 示例

获取 110013.XSHG 的截止某日的转股价变动情况：

```pycon
>>> convertible.get_conversion_price('110013.XSHG', end_date=20110704)
                     conversion_price  effective_date
order_book_id  info_date
110013.XSHG  2011-01-21  7.29              2011-01-25
              2011-07-04  7.27              2011-07-04
```
