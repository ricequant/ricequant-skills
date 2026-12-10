# fund.get_stock_change

<a id="rqdata-API-fund-get_stock_change"></a>
<a id="rqdata-API-fund-get_stock_change-params"></a>
<a id="rqdata-API-fund-get_stock_change-return"></a>
<a id="rqdata-API-fund-get_stock_change-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_stock_change`（第 1509 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_stock_change(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取基金报告期内重大股票持仓变动情况

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询的开始日期，默认为最新一期数据

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询的结束日期，默认为最新一期数据

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame | None
索引为 (fund_id, date)；无数据时返回 None。
包含以下数据列：

- order_book_id : str, 股票合约代码

- weight : float, 持仓百分比

- market_value : float, 持仓市值

- change_type : str, 变动类型。1-买入，2-卖出

## 示例

```pycon
>>> fund.get_stock_change('519933', '20190101', '20191001')
                   order_book_id  market_value  weight  change_type
fund_id date
519933  2019-06-30   600004.XSHG     1005822.0  0.1384            2
        2019-06-30   000921.XSHE      361296.0  0.0497            2
...
```
