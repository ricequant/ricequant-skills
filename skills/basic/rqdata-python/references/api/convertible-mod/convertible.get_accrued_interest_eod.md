# convertible.get_accrued_interest_eod

<a id="rqdata-API-convertible-get_accrued_interest_eod"></a>
<a id="rqdata-API-convertible-get_accrued_interest_eod-params"></a>
<a id="rqdata-API-convertible-get_accrued_interest_eod-return"></a>
<a id="rqdata-API-convertible-get_accrued_interest_eod-example"></a>

模块：可转债。来源：`rqdatac/services/convertible.py` 中的 `get_accrued_interest_eod`（第 1063 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
convertible.get_accrued_interest_eod(order_book_ids, start_date=None, end_date=None)
```

获取可转债应计利息数据，应计利息从转债起息日起算

## 参数

**`order_book_ids`** — `str | list[str]`

可转债合约代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

查询起始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

查询截止日期，start_date ,end_date 不传参数时默认返回最近三个月的数据

## 返回

pd.DataFrame
索引为日期，列为order_book_ids的DataFrame

## 示例

获取指定可转债的应计利息数据

```pycon
>>> convertible.get_accrued_interest_eod('110072.XSHG','20200805','20201101')
            110072.XSHG
date
2020-08-18 0.000000
2020-08-19 0.000548
2020-08-20 0.001096
2020-08-21 0.001644
2020-08-22 0.002192
...
2020-10-28 0.038904
2020-10-29 0.039452
2020-10-30 0.040000
2020-10-31 0.040548
2020-11-01 0.041096
```
