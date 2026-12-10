# get_concept

<a id="rqdata-API-get-concept"></a>
<a id="rqdata-API-get-concept-params"></a>
<a id="rqdata-API-get-concept-return"></a>
<a id="rqdata-API-get-concept-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/concept.py` 中的 `get_concept`（第 128 行）。

```python
get_concept(concepts, start_date=None, end_date=None, market='cn')
```

获取所选概念对应股票列表

## 参数

**`concepts`** — `str or multiple str`

概念名称。可以从概念列表中选择一个或多个概念填写

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询 股票纳入概念日期 开始时间，不传入默认返回所有时段数据

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询 股票纳入概念日期 结束时间，不传入默认返回所有时段数据

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
index 为 concept 名字
包含以下字段：

- order_book_id : str, 合约代码

- inclusion_date : pandas.Timestamp, 股票纳入概念日期

## 示例

```pycon
>>> get_concept(['ETC概念','维生素'],start_date='2019-01-01', end_date='2021-01-01')
 order_book_id inclusion_date
concept
ETC概念 000938.XSHE 2019-07-15
ETC概念 002104.XSHE 2019-10-16
ETC概念 002161.XSHE 2019-08-08
维生素 000597.XSHE 2019-08-12
维生素 000952.XSHE 2019-08-12
维生素 002001.XSHE 2019-08-12
```
