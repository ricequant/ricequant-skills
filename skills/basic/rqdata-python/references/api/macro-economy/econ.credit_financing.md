# econ.credit_financing

<a id="rqdata-API-econ-credit_financing"></a>
<a id="rqdata-API-econ-credit_financing-param"></a>
<a id="rqdata-API-econ-credit_financing-return"></a>
<a id="rqdata-API-econ-credit_financing-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `credit_financing`（第 1143 行）。

```python
econ.credit_financing(factors=None, scope=None, start_date=None, end_date=None, market='cn')
```

获取货币信用 /社会融资/存贷款数据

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

获取 金融机构各项存款余额(本外币)_福建省_当月 20260101 ~ 20260701 的数据

```pycon
>>> econ.credit_financing(factors='金融机构各项存款余额(本外币)_福建省_当月', start_date=20260101, end_date=20260701)
                                  start_date   end_date         value      rice_create_tm
factor                 info_date
金融机构各项存款余额(本外币)_福建省_当月 2026-01-30 2025-12-01 2025-12-31  94115.193116 2026-08-06 14:02:04
                       2026-03-03 2026-01-01 2026-01-31  96032.615324 2026-08-06 14:02:04
                       2026-03-31 2026-02-01 2026-02-28  94491.949593 2026-08-06 14:02:04
                       2026-04-29 2026-03-01 2026-03-31  97719.201107 2026-08-06 14:02:04
                       2026-05-29 2026-04-01 2026-04-30  95340.199639 2026-08-06 14:02:05
                       2026-06-30 2026-05-01 2026-05-31  94771.984886 2026-08-06 14:02:05
```
