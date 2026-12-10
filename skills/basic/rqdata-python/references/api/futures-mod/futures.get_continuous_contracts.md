# futures.get_continuous_contracts

<a id="rqdata-API-futures.get_continuous_contracts"></a>
<a id="rqdata-API-futures-get_continuous_contracts-params"></a>
<a id="rqdata-API-futures-get_continuous_contracts-return"></a>
<a id="rqdata-API-futures-get_continuous_contracts-example"></a>

模块：期货。来源：`rqdatac/services/future.py` 中的 `get_continuous_contracts`（第 1388 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [期货口径](../../futures-conventions.md)

```python
futures.get_continuous_contracts(underlying_symbol, start_date, end_date, type='front_month', market='cn')
```

获取股指期货当月等连续合约。

## 参数

**`underlying_symbol`** — `str`

期货合约品种，目前仅支持股指品种

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

结束日期

**`type`** — `str, optional`

类型，默认为 front_month
front_month - 近月，next_month - 次月，current_quarter - 季月，next_quarter - 远季

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pandas.Series
连续合约 order_book_id

## 示例

```pycon
>>> futures.get_continuous_contracts('IF', 20250616, 20250701,'front_month')
20250616    IF2506
20250617    IF2506
20250618    IF2506
20250619    IF2506
20250620    IF2506
20250623    IF2507
20250624    IF2507
20250625    IF2507
20250626    IF2507
20250627    IF2507
20250630    IF2507
20250701    IF2507
```
