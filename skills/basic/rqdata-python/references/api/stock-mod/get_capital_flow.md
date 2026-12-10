# get_capital_flow

<a id="rqdata-API-get_capital_flow"></a>
<a id="rqdata-API-get_capital_flow-params"></a>
<a id="rqdata-API-get_capital_flow-return"></a>
<a id="rqdata-API-get_capital_flow-tip"></a>
<a id="rqdata-API-get_capital_flow-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/get_capital_flow.py` 中的 `get_capital_flow`（第 199 行）。

```python
get_capital_flow(order_book_ids, start_date=None, end_date=None, frequency='1d', market='cn')
```

获取某只股票或股票列表的资金流入流出信息。目前仅支持中国市场。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`frequency`** — `str, optional`

默认为'1d' 即单日级别，另支持'1m'和'tick'。目前不支持 resample，即 5d,5m 等分时图无内置

**`market`** — `str, optional`

默认是中国市场('cn')，目前仅支持中国市场

## 返回

pandas.DataFrame
日线及分钟线返回的字段：

- order_book_id : str, 合约代码，索引一

- date 或 datetime : pandas.Timestamp, 时间，索引二

- buy_volume : int, 主动买的股数

- buy_value : int, 主动买的合计金额

- sell_volume : int, 主动卖的股数

- sell_value : int, 主动卖的合计金额

快照级别返回的字段：

- order_book_id : str, 合约代码，索引一

- datetime : pandas.Timestamp, 时间，索引二

- direction : int, 1 为主动买，-1 为主动卖

- volume : int, 变动股数

- value : int, 变动金额

A 股 / 日线及分钟线返回的字段：：

- date 或 datetime : pandas.Timestamp, 时间，索引二

## 示例

获取平安银行某日快照级别资金流入流出：

```pycon
>>> get_capital_flow('000001.XSHE',start_date=20190412,end_date=20190412,frequency='tick')
  direction  value  volume
datetime
2019-04-12 09:25:03  1  4311404  319600
```
