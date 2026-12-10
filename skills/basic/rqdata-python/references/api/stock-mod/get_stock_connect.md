# get_stock_connect

<a id="rqdata-API-get_stock_connect"></a>
<a id="rqdata-API-get_stock_connect-params"></a>
<a id="rqdata-API-get_stock_connect-return"></a>
<a id="rqdata-API-get_stock_connect-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/stock_status.py` 中的 `get_stock_connect`（第 323 行）。

```python
get_stock_connect(order_book_ids, start_date=None, end_date=None, fields=None)
```

获取股票或者股票列表在一段时间内的在香港上市交易的持股情况。

## 参数

**`order_book_ids`** — `str`

可输入 order_book_id 或 symbol。另，
1、输入'shanghai_connect'可返回沪股通的全部股票数据。
2、输入'shenzhen_connect'可返回深股通的全部股票数据。
3、输入'all_connect'可返回沪股通、深股通的全部股票数据。

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，默认 None。日期均不指定时查询最近三个月；仅指定结束日期时，开始日期取结束日期前三个月。

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，默认 None。日期均不指定时截止到当天；仅指定开始日期时，结束日期取开始日期后三个月。

**`fields`** — `str | list[str], optional`

默认为所有字段。见下方列表

## 返回

pandas.DataFrame | None
以 (order_book_id, trading_date) 为索引；无数据时返回 None。
包含以下字段：

- shares_holding : float, 持股量

- holding_ratio : float, 持股比例

- adjusted_holding_ratio : float, 调整后持股比例

## 示例

获取德赛电池持股概况

```pycon
>>> get_stock_connect('000049.XSHE',start_date='2018-05-08',end_date='2018-05-10')
                            shares_holding holding_ratio    adjusted_holding_ratio
order_book_id   trading_date
000049.XSHE     2018-05-08 194295.0 0.09             0.0947
                2018-05-09 144228.0 0.07             0.0703
                2018-05-10 136628.0 0.06             0.0666
```
