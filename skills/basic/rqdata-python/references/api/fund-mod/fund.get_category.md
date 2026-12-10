# fund.get_category

<a id="rqdata-API-fund-get_category"></a>
<a id="rqdata-API-fund-get_category-params"></a>
<a id="rqdata-API-fund-get_category-return"></a>
<a id="rqdata-API-fund-get_category-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_category`（第 2120 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_category(category, date=None, source='gildata', market='cn')
```

获取指定分类下所属基金列表

## 参数

**`category`** — `dict`

以 dict 的形式输入：支持输入多个 category_type、category。
结构为{"category_type":["category"],"category_type":["category"]} ,可参考范例帮助理解。

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

默认最新日期

**`source`** — `str, optional`

分类来源，目前仅支持 'gildata' 聚源分类

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

list[str]
返回 order_book_id 列表

## 示例

```pycon
>>> fund.get_category(category={"concept": ["人工智能","MSCI概念"], "size": "large","operating_style":"flexible"})
['040001', '202005', '270021', ...]
```
