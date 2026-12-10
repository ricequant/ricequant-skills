# fund.get_term_to_maturity

<a id="rqdata-API-fund-get_term_to_maturity"></a>
<a id="rqdata-API-fund-get_term_to_maturity-params"></a>
<a id="rqdata-API-fund-get_term_to_maturity-return"></a>
<a id="rqdata-API-fund-get_term_to_maturity-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_term_to_maturity`（第 1560 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_term_to_maturity(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取货币型基金的持仓剩余期限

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

pandas.DataFrame
索引为 (order_book_id, date)。
包含以下数据列：

- term : str, 剩余期限范围

- weight : float, 剩余期限占资产净值比例

## 示例

```pycon
>>> fund.get_term_to_maturity('050003','20190101','20191120')
           term  weight
date
2019-03-31     0_30  0.5013
2019-03-31    30_60  0.1077
...
```
