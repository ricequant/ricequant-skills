# econ.get_gold_reserves

<a id="rqdata-API-econ-get_gold_reserves"></a>
<a id="rqdata-API-econ-get_gold_reserves-param"></a>
<a id="rqdata-API-econ-get_gold_reserves-return"></a>
<a id="rqdata-API-econ-get_gold_reserves-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `get_gold_reserves`（第 314 行）。

```python
econ.get_gold_reserves(start_date=None, end_date=None)
```

获取黄金储备数据，单位为亿美元

## 参数

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

## 返回

pandas.Series
索引项说明：date（pandas.Timestamp, 月度日期，作为返回表的索引。查询区间内每个月都会出现。）。
index为date，值为对应的

- value : float, 黄金储备，单位为亿美元。没有该月接口数据时为空值。

## 示例

```pycon
>>> econ.get_gold_reserves("2024-01-01", "2026-06-01")
date
2024-01-01        2235.41
2024-02-01        2257.32
```
