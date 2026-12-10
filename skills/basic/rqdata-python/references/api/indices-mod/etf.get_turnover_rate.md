# etf.get_turnover_rate

<a id="rqdata-API-etf_get_turnover_rate"></a>
<a id="rqdata-API-etf_get_turnover_rate-params"></a>
<a id="rqdata-API-etf_get_turnover_rate-return"></a>
<a id="rqdata-API-etf_get_turnover_rate-example"></a>

模块：指数与场内 ETF。来源：`rqdatac/services/etf.py` 中的 `get_turnover_rate`（第 271 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
etf.get_turnover_rate(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取ETF换手率

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`market`** — `str, optional`

默认是中国内地市场('cn') 。

## 返回

pandas.DataFrame
以(order_book_id, datetime)为二级索引，包含以下字段：

- turnover_rate : float, 换手率 不复权日成交量 / 日份额

## 示例

```pycon
>>> etf.get_turnover_rate(['589100.XSHG', '589720.XSHG'], 20260701, 20260710)
                          turnover_rate
order_book_id datetime
589100.XSHG   2026-07-01       0.131440
              2026-07-02       0.085617
              2026-07-03       0.070289
              2026-07-06       0.068597
              2026-07-07       0.052200
              2026-07-08       0.093143
              2026-07-09       0.096521
              2026-07-10       0.120556
589720.XSHG   2026-07-01       0.476016
              2026-07-02       0.411111
              2026-07-03       0.386761
              2026-07-06       0.485991
              2026-07-07       0.399026
              2026-07-08       0.292372
              2026-07-09       0.296490
              2026-07-10       0.374282
```
