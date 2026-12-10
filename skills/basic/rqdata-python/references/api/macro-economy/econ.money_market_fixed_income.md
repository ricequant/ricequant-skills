# econ.money_market_fixed_income

<a id="rqdata-API-econ-money_market_fixed_income"></a>
<a id="rqdata-API-econ-money_market_fixed_income-param"></a>
<a id="rqdata-API-econ-money_market_fixed_income-return"></a>
<a id="rqdata-API-econ-money_market_fixed_income-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `money_market_fixed_income`（第 967 行）。

```python
econ.money_market_fixed_income(factors=None, scope=None, start_date=None, end_date=None, market='cn')
```

获取利率/收益率曲线/公开市场指标数据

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

获取 中期借贷便利(MLF)_到期量 20260601 ~ 20260701 的数据

```pycon
>>> econ.money_market_fixed_income(factors='中期借贷便利(MLF)_到期量', start_date=20260601, end_date=20260701)
                           start_date   end_date   value      rice_create_tm
factor          info_date
中期借贷便利(MLF)_到期量 2026-06-25 2026-05-25 2026-06-25  3000.0 2026-08-06 14:07:20
```
