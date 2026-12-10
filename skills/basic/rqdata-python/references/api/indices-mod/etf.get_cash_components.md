# etf.get_cash_components

<a id="rqdata-API-etf-get_cash_components"></a>
<a id="rqdata-API-etf-get_cash_components-params"></a>
<a id="rqdata-API-etf-get_cash_components-return"></a>
<a id="rqdata-API-etf-get_cash_components-example"></a>

模块：指数与场内 ETF。来源：`rqdatac/services/etf.py` 中的 `get_cash_components`（第 76 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
etf.get_cash_components(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取 ETF 现金差额数据

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，start_date ,end_date 不传参数时默认返回所有数据

**`market`** — `str, optional`

(Default value = "cn")

## 返回

pandas.DataFrame
index 为 (order_book_id, date)
包含以下字段：

- date : pandas.Timestamp, 预估日期

- pre_date : pandas.Timestamp, 交易日期

- cash_component : float, 现金差额（单位:元）

- nav_per_basket : float, 最小申购赎回单位资产净值（单位:元）

- est_cash_component : float, 预估现金差额（单位:元）

- max_cash_ratio : float, 现金替代上限

- unit_subscribe_redeem : float, 最小申赎单位（份）

## 示例

获取单个 ETF 现金差额数据

```pycon
>>> etf.get_cash_components('510050.XSHG','20191201','20191205')
```

order_book_id date cash_component est_cash_component max_cash_ratio nav_per_basket pre_date
510050.XSHG 2019-12-02 55959.24 31237.24 0.5 2646969.24 2019-11-29
510050.XSHG 2019-12-03 31488.64 35832.64 0.5 2608899.64 2019-12-02
...

获取多个 ETF 现金差额数据

```pycon
>>> etf.get_cash_components(['510050.XSHG','510300.XSHG'],'20191201','20191205')
```

order_book_id date cash_component est_cash_component max_cash_ratio nav_per_basket pre_date
510050.XSHG 2019-12-02 55959.24 31237.24 0.5 2646969.24 2019-11-29
510300.XSHG 2019-12-02 -34311.25 -29329.25 0.5 3501800.75 2019-11-29
...
