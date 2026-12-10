# econ.get_index

<a id="rqdata-API-econ-get_index"></a>
<a id="rqdata-API-econ-get_index-param"></a>
<a id="rqdata-API-econ-get_index-return"></a>
<a id="rqdata-API-econ-get_index-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `get_index`（第 382 行）。

```python
econ.get_index(names, start_date=None, end_date=None)
```

获取行业指数类数据

## 参数

**`names`** — `str | list[str]`

指数中文名称，支持单个或多个名称。

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

## 返回

pandas.DataFrame
index为date，columns为指数名称，value为对应指数值。

- value : float, 指数数据

## 示例

```pycon
>>> econ.get_index(["费城半导体指数", "波罗的海干散货指数"], "2026-01-01", "2026-06-01")
    name       date
    波罗的海干散货指数  2026-01-02     1882.00
            2026-01-05     1851.00
            2026-01-06     1830.00
            2026-01-07     1776.00
            2026-01-08     1718.00
                            ...
    费城半导体指数    2026-05-26    12876.91
            2026-05-27    12702.19
            2026-05-28    12829.14
            2026-05-29    12829.38
            2026-06-01    12965.65
```
