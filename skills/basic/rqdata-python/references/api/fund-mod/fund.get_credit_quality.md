# fund.get_credit_quality

<a id="rqdata-API-fund-get_credit_quality"></a>
<a id="rqdata-API-fund-get_credit_quality-params"></a>
<a id="rqdata-API-fund-get_credit_quality-return"></a>
<a id="rqdata-API-fund-get_credit_quality-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_credit_quality`（第 1700 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_credit_quality(order_book_ids, date=None, market='cn')
```

获取基金债券持仓投资信用评级信息

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询日期，回溯获取距离指定日期最近的债券投资信用评级数据。如不指定日期，则获取所有日期的债券投资评级数据

**`market`** — `str, optional`

指定市场，目前仅有中国市场('cn')的基金数据

## 返回

pandas.DataFrame
索引为 (order_book_id, date)。
包含以下数据列：

- credit_rating : str, 债券信用等级

- bond_sector_rating_type : str, 债券持仓评级类别

- market_value : float, 持仓市值（单位：元）

## 示例

从指定日期回溯，获取最近的基金债券投资信用评级信息。

```pycon
>>> fund.get_credit_quality(['000003','000033'],20200620)
                     credit_rating bond_sector_rating_type  market_value
order_book_id date
000003        2019-12-31           未评级                债券短期信用评级  6.721030e+06
              2019-12-31           AAA                债券长期信用评级  1.083061e+08
...
```
