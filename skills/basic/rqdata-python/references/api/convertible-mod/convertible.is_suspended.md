# convertible.is_suspended

<a id="rqdata-API-convertible-is_suspended"></a>
<a id="rqdata-API-convertible-is_suspended-params"></a>
<a id="rqdata-API-convertible-is_suspended-return"></a>
<a id="rqdata-API-convertible-is_suspended-example"></a>

模块：可转债。来源：`rqdatac/services/convertible.py` 中的 `is_suspended`（第 632 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
convertible.is_suspended(order_book_ids, start_date=None, end_date=None)
```

判断某只可转债或列表在一段时间内是否全天停牌。若在查询期间内转债尚未上市，或已退市，函数则报错提示；若开始日期早于转债上市日期，则以转债上市日期作为开始日期

## 参数

**`order_book_ids`** — `str | list[str]`

可转债合约代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

开始日期，默认为转债上市日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

结束日期，默认为当前日期，如果转债已经退市，则为退市日期

## 返回

pd.DataFrame

## 示例

获取国轩转债从 2020 年 5 月 1 日至 2020 年 5 月 30 日的停牌情况：

```pycon
>>> convertible.is_suspended('128086.XSHE',20200501,20200530)
         128086.XSHE
2020-05-06 False
2020-05-07 False
2020-05-08 False
2020-05-11 False
2020-05-12 False
2020-05-13 False
2020-05-14 False
2020-05-15 False
2020-05-18 False
2020-05-19 False
2020-05-20 True
2020-05-21 True
2020-05-22 True
2020-05-25 True
2020-05-26 True
2020-05-27 True
2020-05-28 True
2020-05-29 False
```
