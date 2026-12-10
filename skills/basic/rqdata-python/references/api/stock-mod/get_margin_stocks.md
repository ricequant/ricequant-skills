# get_margin_stocks

<a id="rqdata-API-get_margin_stocks"></a>
<a id="rqdata-API-get_margin_stocks-params"></a>
<a id="rqdata-API-get_margin_stocks-return"></a>
<a id="rqdata-API-get_margin_stocks-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/stock_status.py` 中的 `get_margin_stocks`（第 564 行）。

```python
get_margin_stocks(date=None, exchange=None, margin_type='stock', market='cn')
```

获取某个日期深证、上证融资融券股票列表。

## 参数

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询日期，默认为今天上一交易日

**`exchange`** — `str, optional`

交易所，默认为 None，返回所有字段。可选字段包括：'XSHE', 'sz' 代表深交所；'XSHG', 'sh' 代表上交所

**`margin_type`** — `str, optional`

'stock' 代表融券卖出，'cash'，代表融资买入，默认为'stock'

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

list
证券列表 - 如果所查询日期没有融资融券股票列表，则返回空 list

## 示例

```pycon
>>> rqdatac.get_margin_stocks(date='2025-01-06', exchange='XSHE', margin_type='cash')[:3]
['000001.XSHE', '000002.XSHE', '000006.XSHE']
```
