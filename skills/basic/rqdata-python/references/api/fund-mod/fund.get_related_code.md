# fund.get_related_code

<a id="rqdata-API-fund-get_related_code"></a>
<a id="rqdata-API-fund-get_related_code-params"></a>
<a id="rqdata-API-fund-get_related_code-return"></a>
<a id="rqdata-API-fund-get_related_code-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_related_code`（第 1404 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_related_code(order_book_ids, market='cn')
```

获取分级基金的分级关系

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`market`** — `str, optional`

指定市场，目前仅有中国市场('cn')的分级基金数据

## 返回

pandas.DataFrame
包含以下字段：

- main_code : str, 平级关系或母子关系的主代码

- related_code : str, 平级关系或母子关系的次代码

- type : str, 分级基金关系：同一基金分级关系 - multi_share， 母子基金分级关系 - parent_and_child， 同一基金不同货币关系（QDII）- multi_currency

- effective_date : pandas.Timestamp, 该条记录的有效起始日

- cancel_date : pandas.Timestamp, 该条记录的失效日

## 示例

```pycon
>>> fund.get_related_code(['000003','000004','005929','160513'])
  main_code related_code              type effective_date cancel_date
0    000003       000004       multi_share     2013-02-20         NaT
1    005929       005930       multi_share     2018-10-12  2019-01-16
2    160513       160514       multi_share     2014-06-10         NaT
...
```
