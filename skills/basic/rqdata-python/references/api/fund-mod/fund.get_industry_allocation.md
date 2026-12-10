# fund.get_industry_allocation

<a id="rqdata-API-fund-get_industry_allocation"></a>
<a id="rqdata-API-fund-get_industry_allocation-params"></a>
<a id="rqdata-API-fund-get_industry_allocation-return"></a>
<a id="rqdata-API-fund-get_industry_allocation-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_industry_allocation`（第 1045 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_industry_allocation(order_book_ids, date=None, market='cn')
```

获取基金权益类持仓行业配置

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询日期，回溯获取距离指定日期最近的数据。如不指定日期，则获取所有日期的数据

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pandas.DataFrame
索引为 (order_book_id, datetime)。
包含以下数据列：

- standard : str, 行业划分标准

- industry : str, 行业名称

- weight : float, 行业占比

- market_value : float, 现持仓市值（单位：元）

## 示例

```pycon
>>> fund.get_industry_allocation('000001',date='20200630')
                       standard          industry  weight  market_value
order_book_id datetime
000001        2020-06-30  CSRC_2012               金融业  0.0003  1.702350e+06
...
```
