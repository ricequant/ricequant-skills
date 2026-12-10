# fund.get_qdii_scope

<a id="rqdata-API-fund-get_qdii_scope"></a>
<a id="rqdata-API-fund-get_qdii_scope-params"></a>
<a id="rqdata-API-fund-get_qdii_scope-return"></a>
<a id="rqdata-API-fund-get_qdii_scope-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_qdii_scope`（第 1930 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_qdii_scope(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取QDII地区配置

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，start_date ,end_date 不传参数时默认返回所有数据

**`market`** — `str, optional`

默认是中国内地市场('cn') 。

## 返回

pandas.DataFrame
包含以下字段：

- date : pandas.Timestamp, 报告期

- region : str, 地区

- market_value : float, 市值(元)

- weight : float, 占净资产比列

## 示例

```pycon
>>> fund.get_qdii_scope('183001','20190101','20200101')
region market_value weight
order_book_id date
183001 2019-03-31 中国香港 12540825.98 20.00
...
```
