# econ.pmi_sentiment_targets

<a id="rqdata-API-econ-pmi_sentiment_targets"></a>
<a id="rqdata-API-econ-pmi_sentiment_targets-param"></a>
<a id="rqdata-API-econ-pmi_sentiment_targets-return"></a>
<a id="rqdata-API-econ-pmi_sentiment_targets-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `pmi_sentiment_targets`（第 1386 行）。

```python
econ.pmi_sentiment_targets(factors=None, scope=None, start_date=None, end_date=None, market='cn')
```

获取景气与信心调查数据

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

获取 消费者预期指数_北京市_当季 20260101 ~ 20260701 的数据

```pycon
>>> econ.pmi_sentiment_targets(factors='消费者预期指数_北京市_当季', start_date=20260101, end_date=20260701)
                          start_date   end_date  value      rice_create_tm
factor         info_date
消费者预期指数_北京市_当季 2026-01-21 2025-10-01 2025-12-31  104.4 2026-08-06 14:07:56
```
