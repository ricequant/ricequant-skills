# get_eligible_securities_margin

<a id="rqdata-API-get_eligible_securities_margin"></a>
<a id="rqdata-API-get_eligible_securities_margin-params"></a>
<a id="rqdata-API-get_eligible_securities_margin-return"></a>
<a id="rqdata-API-get_eligible_securities_margin-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/stock_status.py` 中的 `get_eligible_securities_margin`（第 671 行）。

```python
get_eligible_securities_margin(date=None, exchange=None, market='cn')
```

获取某个日期深证、上证融资融券可充抵保证金证券信息。

## 参数

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询日期，默认为今天上一交易日

**`exchange`** — `str, optional`

交易所，默认为 None，返回所有字段。可选字段包括：'XSHE', 'sz' 代表深交所；'XSHG', 'sh' 代表上交所

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

list
证券列表 - 如果所查询日期没有融资融券可充抵保证金证券列表，则返回空 list

## 示例

```pycon
>>> rqdatac.get_eligible_securities_margin(date='2025-01-06', exchange='XSHE')[:3]
['000040.XSHE', '002336.XSHE', '000584.XSHE']
```
