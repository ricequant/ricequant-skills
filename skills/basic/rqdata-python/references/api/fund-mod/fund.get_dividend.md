# fund.get_dividend

<a id="rqdata-API-fund-get_dividend"></a>
<a id="rqdata-API-fund-get_dividend-params"></a>
<a id="rqdata-API-fund-get_dividend-return"></a>
<a id="rqdata-API-fund-get_dividend-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_dividend`（第 616 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_dividend(order_book_ids, market='cn')
```

获取基金分红信息

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`market`** — `str, optional`

(Default value = "cn")

## 返回

pandas.DataFrame | None
索引为 (order_book_id, ex_dividend_date)；ex_dividend_date 为除权除息日。无数据时返回 None。
包含以下数据列：

- book_closure_date : pandas.Timestamp, 权益登记日

- dividend_before_tax : float, 每份税前分红

- payable_date : pandas.Timestamp, 分红发放日

## 示例

```pycon
>>> fund.get_dividend('050116')
                               book_closure_date payable_date  dividend_before_tax
order_book_id ex_dividend_date
050116        2012-01-17              2012-01-17   2012-01-19                0.002
              2013-01-16              2013-01-16   2013-01-18                0.013
...
```
