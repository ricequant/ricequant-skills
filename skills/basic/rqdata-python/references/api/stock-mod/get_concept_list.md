# get_concept_list

<a id="rqdata-API-concept_list"></a>
<a id="rqdata-API-concept_list-params"></a>
<a id="concept-API-concept_list-return"></a>
<a id="concept-API-concept_list-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/concept.py` 中的 `get_concept_list`（第 80 行）。

```python
get_concept_list(start_date=None, end_date=None, market='cn')
```

获得股票概念列表。

## 参数

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询 概念纳入日期 开始时间，不传入默认返回所有时段数据

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询 概念纳入日期 结束时间，不传入默认返回所有时段数据

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.Series

## 示例

```pycon
>>> get_concept_list(start_date='2019-01-01', end_date='2020-01-01')
date
2019-01-17    360私有化
2019-01-17      油气改革
2019-01-17    浦东国资改革
2019-01-17     海南自贸区
2019-01-17      海绵城市
               ...
2019-07-15     ETC概念
2019-07-17     光刻机概念
2019-08-12       维生素
2019-12-12      胎压监测
2019-12-20      无线耳机
```
