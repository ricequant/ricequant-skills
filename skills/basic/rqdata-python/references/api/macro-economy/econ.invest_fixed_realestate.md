# econ.invest_fixed_realestate

<a id="rqdata-API-econ-invest_fixed_realestate"></a>
<a id="rqdata-API-econ-invest_fixed_realestate-param"></a>
<a id="rqdata-API-econ-invest_fixed_realestate-return"></a>
<a id="rqdata-API-econ-invest_fixed_realestate-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `invest_fixed_realestate`（第 1023 行）。

```python
econ.invest_fixed_realestate(factors=None, scope=None, start_date=None, end_date=None, market='cn')
```

获取固定资产投资和房地产数据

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

获取 房屋竣工面积_住宅_海南省_累计值_月 20260101 ~ 20260701 的数据

```pycon
>>> econ.invest_fixed_realestate(factors='房屋竣工面积_住宅_海南省_累计值_月', start_date=20260101, end_date=20260701)
                               start_date   end_date         value      rice_create_tm
factor              info_date
房屋竣工面积_住宅_海南省_累计值_月 2026-01-22 2025-01-01 2025-12-31  5.800800e+10 2026-08-06 14:04:21
                    2026-03-23 2026-01-01 2026-02-28  6.508000e+09 2026-08-06 14:04:21
                    2026-04-21 2026-01-01 2026-03-31  9.614000e+09 2026-08-06 14:04:21
                    2026-05-21 2026-01-01 2026-04-30  1.868700e+10 2026-08-06 14:04:21
                    2026-06-22 2026-01-01 2026-05-31  2.453700e+10 2026-08-06 14:04:21
```
