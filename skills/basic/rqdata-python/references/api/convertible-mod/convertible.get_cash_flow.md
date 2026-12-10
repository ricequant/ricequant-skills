# convertible.get_cash_flow

<a id="rqdata-API-convertible-get_cash_flow"></a>
<a id="rqdata-API-convertible-get_cash_flow-params"></a>
<a id="rqdata-API-convertible-get_cash_flow-return"></a>
<a id="rqdata-API-convertible-get_cash_flow-example"></a>

模块：可转债。来源：`rqdatac/services/convertible.py` 中的 `get_cash_flow`（第 372 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
convertible.get_cash_flow(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取可转债合约的现金流数据

## 参数

**`order_book_ids`** — `str | list[str]`

可转债合约代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

开始日期，默认为初始的兑付日

**`end_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

结束日期，默认则返回开始日期后续所有兑付日

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pd.DataFrame
索引为 (order_book_id, payment_date), payment_date 为理论兑付日

包含以下字段：

- payment_date_act : pd.Timestamp - 实际兑付日

- record_date : pd.Timestamp - 债券登记日

- interest_payment_pretax : float - 每百元面额付息(税前)

- interest_payment : float - 每百元面额付息

- principal_payment : float - 每百元面额兑付现金

- cash_flow_pretax : float - 税前现金流

- cash_flow : float - 税后现金流

## 示例

获取 110032.XSHG 的现金流情况：

```pycon
>>> convertible.get_cash_flow('110032.XSHG')
                            record_date cash_flow_pretax principal_payment interest_payment_pretax   payment_date_act cash_flow interest_payment
order_book_id payment_date
110032.XSHG     2017-01-04       2017-01-03 0.200             0.0                 0.200                   2017-01-10     0.1600     0.1600
                2018-01-04       2018-01-03 0.500             0.0                 0.500                   2018-01-10     0.4000     0.4000
                2019-01-04       2019-01-03 1.000             0.0                 1.000                   2019-01-10     0.8000     0.8000
                2019-03-20       2019-03-19 100.304             100.0             0.304                   2019-03-26     100.2432 0.2432
```
