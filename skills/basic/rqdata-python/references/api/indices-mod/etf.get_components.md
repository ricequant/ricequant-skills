# etf.get_components

<a id="rqdata-API-etf-get_components"></a>
<a id="rqdata-API-etf-get_components-params"></a>
<a id="rqdata-API-etf-get_components-return"></a>
<a id="rqdata-API-etf-get_etf_components-example"></a>

模块：指数与场内 ETF。来源：`rqdatac/services/etf.py` 中的 `get_components`（第 16 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
etf.get_components(order_book_ids, date=None, market='cn')
```

获取 ETF 申赎清单

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

交易日期，默认为当天

**`market`** — `str, optional`

(Default value = "cn")

## 返回

pandas.DataFrame
索引为 (order_book_id, trading_date)。
包含以下数据列：

- stock_amount : float, 股票数量

- cash_substitute : str, 现金替代规则

- cash_substitute_proportion : float, 现金替代比例

- fixed_cash_substitute : float, 固定现金金额（上交所字段，深交所是用申购替换金额填充该字段）

- redeem_cash_substitute : float, 赎回替代金额(元)（深交所）

## 示例

```pycon
>>> etf.get_components('510050.XSHG', date=20190117)
```

stock_code  stock_amount cash_substitute  cash_substitute_proportion  fixed_cash_substitute redeem_cash_substitute
order_book_id trading_date
510050.XSHG   2019-01-17    600000.XSHG          5600              允许                         0.1                    NaN                   None
              2019-01-17    600016.XSHG         11900              允许                         0.1                    NaN                   None
...
