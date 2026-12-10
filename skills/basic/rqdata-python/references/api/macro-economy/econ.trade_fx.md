# econ.trade_fx

<a id="rqdata-API-econ-trade_fx"></a>
<a id="rqdata-API-econ-trade_fx-param"></a>
<a id="rqdata-API-econ-trade_fx-return"></a>
<a id="rqdata-API-econ-trade_fx-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `trade_fx`（第 910 行）。

```python
econ.trade_fx(factors=None, scope=None, start_date=None, end_date=None, market='cn')
```

获取进出口/外汇/外债指标数据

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

获取 美元兑人民币汇率_预测值_瑞银证券_月 20260101 ~ 20260701 的数据

```pycon
>>> econ.trade_fx(factors='美元兑人民币汇率_预测值_瑞银证券_月', start_date=20260101, end_date=20260701)
                               start_date   end_date  value      rice_create_tm
factor              info_date
美元兑人民币汇率_预测值_瑞银证券_月 2026-01-12 2025-12-31 2026-12-31    7.0 2026-08-06 14:09:24
                    2026-01-12 2026-12-31 2027-12-31    6.9 2026-08-06 14:09:24
```
