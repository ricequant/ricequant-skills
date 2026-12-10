# econ.insurance_indicators

<a id="rqdata-API-econ-insurance_indicators"></a>
<a id="rqdata-API-econ-insurance_indicators-param"></a>
<a id="rqdata-API-econ-insurance_indicators-return"></a>
<a id="rqdata-API-econ-insurance_indicators-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `insurance_indicators`（第 1264 行）。

```python
econ.insurance_indicators(factors=None, scope=None, start_date=None, end_date=None, market='cn')
```

获取保险指标数据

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

获取 原保险保费收入_浙江省_累计值 20260101 ~ 20260701 的数据

```pycon
>>> econ.insurance_indicators(factors='原保险保费收入_浙江省_累计值', start_date=20260101, end_date=20260701)
                           start_date   end_date       value      rice_create_tm
factor          info_date
原保险保费收入_浙江省_累计值 2026-01-31 2025-01-01 2025-12-31  45651200.0 2026-08-06 14:02:43
                2026-03-30 2026-01-01 2026-01-31   8386800.0 2026-08-06 14:02:43
                2026-03-30 2026-01-01 2026-02-28  11772300.0 2026-08-06 14:02:43
                2026-04-27 2026-01-01 2026-03-31  16547400.0 2026-08-06 14:02:43
                2026-05-28 2026-01-01 2026-04-30  19696300.0 2026-08-06 14:02:43
                2026-06-29 2026-01-01 2026-05-31  23208200.0 2026-08-06 14:02:43
```
