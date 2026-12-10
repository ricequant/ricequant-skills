# get_restricted_shares

<a id="rqdata-API-get_restricted_shares"></a>
<a id="rqdata-API-get_restricted_shares-params"></a>
<a id="rqdata-API-get_restricted_shares-return"></a>
<a id="rqdata-API-get_restricted_shares-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/stock_status.py` 中的 `get_restricted_shares`（第 1444 行）。

```python
get_restricted_shares(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取限售解禁明细数据

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，给出单个或多个 order_book_id

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期。注：如使用开始日期，则必填结束日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期。注：若使用结束日期，则开始日期必填

**`market`** — `str, optional`

默认是中国内地市场('cn') 。

## 返回

pandas.DataFrame
索引为 (order_book_id, info_date)。
索引项说明：order_book_id（str, 合约代码）；info_date（pandas.Timestamp, 发布日期）。
包含以下数据列：

- relieve_date : pandas.Timestamp, 解禁日期

- shareholder_attr : str, 股东属性

- relieve_shares : float, 解除限售股份数量(股)

- auctual_relieve_shares : float, 实际上市流通数量(股)(提供范围为 2024-01-01 至今)

- reason : str, 解禁原因

- rice_create_tm : pandas.Timestamp, 米筐入库时间

## 示例

获取一个合约某个时间段内的解禁明细数据

```pycon
>>> rqdatac.get_restricted_shares('000001.XSHE',20100101,20240101)
                         relieve_date          shareholder_name shareholder_attr  relieve_shares auctual_relieve_shares       reason
order_book_id info_date
000001.XSHE   2010-06-25   2010-06-28          中国平安保险（集团）股份有限公司               企业    1.812557e+08                   None     股权分置限售流通
              2010-09-16   2013-11-12            中国平安人寿保险股份有限公司               企业    6.073280e+08                   None   增发A股法人配售上市
```
