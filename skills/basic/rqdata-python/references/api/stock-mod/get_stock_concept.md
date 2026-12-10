# get_stock_concept

<a id="rqdata-API-get_stock_concept"></a>
<a id="rqdata-API-get_stock_concept-params"></a>
<a id="rqdata-API-get_stock_concept-return"></a>
<a id="rqdata-API-get_stock_concept-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/concept.py` 中的 `get_stock_concept`（第 174 行）。

```python
get_stock_concept(order_book_ids, market='cn')
```

获取单支或多支股票所对应的所有概念标签

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可输入 order_book_id, order_book_id list

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
包含以下字段：

- order_book_id : str, index, 合约代码

- concept : str, index, 所输入合约代码对应的概念

- inclusion_date : pandas.Timestamp, column, 股票纳入概念日期

## 示例

```pycon
>>> get_stock_concept (['000002.XSHE','000504.XSHE'])
                      concept
order_book_id inclusion_date
000002.XSHE     2019-01-17 房地产
                2019-01-17 深港通
                2019-01-17 租售同权
                2019-01-17 广东自贸区
                2019-01-22 举牌概念
                2019-03-04 粤港澳大湾区
```
