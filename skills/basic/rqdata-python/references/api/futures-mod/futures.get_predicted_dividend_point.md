# futures.get_predicted_dividend_point

<a id="rqdata-API-futures-get_predicted_dividend_point"></a>
<a id="rqdata-API-futures-get_predicted_dividend_point-params"></a>
<a id="rqdata-API-futures-get_predicted_dividend_point-return"></a>
<a id="rqdata-API-futures-get_predicted_dividend_point-example"></a>

模块：期货。来源：`rqdatac/services/future.py` 中的 `get_predicted_dividend_point`（第 1438 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [期货口径](../../futures-conventions.md)

```python
futures.get_predicted_dividend_point(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取股指期货分红点位预测数据


**`order_book_ids`**：股指期货合约代码或代码列表

**`start_date`**：开始日期

**`end_date`**：结束日期

**`market`**：目前只支持中国市场，默认为 'cn'

## 返回

pandas.DataFrame | None
索引为 (order_book_id, date)

- dividend_points : float, 预测分红点位

## 示例

```pycon
>>> rqdatac.futures.get_predicted_dividend_point(
...     ['IH2512', 'IH2601'],
...     start_date='2025-11-28',
...     end_date='2025-11-28',
... )
                          dividend_points
order_book_id date
IH2512        2025-11-28         4.214274
IH2601        2025-11-28         6.006543
...
```
