# get_shares

<a id="rqdata-API-get_shares_hk"></a>
<a id="rqdata-API-get_shares_hk-params"></a>
<a id="rqdata-API-get_shares_hk-return"></a>
<a id="rqdata-API-get_shares_hk-example"></a>

模块：港股。来源：`rqdatac/services/stock_status.py` 中的 `get_shares`（第 739 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
get_shares(order_book_ids, start_date=None, end_date=None, fields=None, market='cn')
```

获取股票或者股票列表在一段时间内的股本数据（包含起止日期）。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，不传入 start_date ,end_date 则 默认返回最近三个月的数据

**`fields`** — `str | list[str], optional`

默认为所有字段。见下方列表

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；'hk' - 香港市场

## 返回

pandas.DataFrame | None
以 (order_book_id, date) 为索引；无数据时返回 None。
包含以下字段：

- total : float, 总股本

- circulation_a : float, 流通 A 股

- management_circulation : float, 已过禁售期的高管持有的股份（已废弃）

- non_circulation_a : float, 非流通 A 股

- total_a : float, A 股总股本

- free_circulation : float, 自由流通股本（提供范围为 2005 年至今）

- preferred_shares : float, 优先股

- rice_create_tm : pandas.Timestamp, 米筐入库时间

- authorized_shares : float, 法定股数(股)

- not_hk_shares : float, 非港股股数(股)

- total_hk : float, 已上市港股股数(股)

- total_hk1 : float, 可在港股交易的股数(股)

## 示例

获取平安银行总股本数据

```pycon
>>> get_shares('000001.XSHE', start_date='20160801', end_date='20160806', fields='total')
                                total      rice_create_tm
order_book_id date
000001.XSHE   2016-08-01  17170411366 2019-11-28 16:07:49
              2016-08-02  17170411366 2019-11-28 16:07:49
```
