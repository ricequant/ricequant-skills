# econ.production_indicators

<a id="rqdata-API-econ-production_indicators"></a>
<a id="rqdata-API-econ-production_indicators-param"></a>
<a id="rqdata-API-econ-production_indicators-return"></a>
<a id="rqdata-API-econ-production_indicators-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `production_indicators`（第 1083 行）。

```python
econ.production_indicators(factors=None, scope=None, start_date=None, end_date=None, market='cn')
```

获取 GDP/工业增加值/产值数据

## 参数

**`factors`** — `str | list[str] | None`

宏观因子名称

**`scope`** — `str | None`

因子大类名称  factors/scope需任传一个，不可以同时为None

**`start_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp | None`

查询起始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp | None`

查询截止日期 start_date/end_date都不传则默认返回最近三年数据

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pandas.DataFrame
索引为 (factor, info_date)。
包含以下字段：

- start_date : pandas.Timestamp

- end_date : pandas.Timestamp

- value : float

- rice_create_tm : pandas.Timestamp

## 示例

获取 规模以上工业增加值_石油和天然气开采业_累计同比_月 20260101 ~ 20260701 的数据

```pycon
>>> econ.production_indicators(factors='规模以上工业增加值_石油和天然气开采业_累计同比_月', start_date=20260101, end_date=20260701)
                                      start_date   end_date  value      rice_create_tm
factor                     info_date
规模以上工业增加值_石油和天然气开采业_累计同比_月 2026-01-19 2025-01-01 2025-12-31    4.2 2026-08-06 14:09:07
                           2026-03-16 2026-01-01 2026-02-28    5.8 2026-08-06 14:09:07
                           2026-04-16 2026-01-01 2026-03-31    7.0 2026-08-06 14:09:07
                           2026-05-18 2026-01-01 2026-04-30    6.5 2026-08-06 14:09:07
                           2026-06-16 2026-01-01 2026-05-31    5.5 2026-08-06 14:09:07
```
