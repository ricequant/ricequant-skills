# get_split

<a id="rqdata-API-get_split"></a>
<a id="rqdata-API-get_split-params"></a>
<a id="rqdata-API-get_split-return"></a>
<a id="rqdata-API-get_split-example"></a>

模块：港股。来源：`rqdatac/services/market_data.py` 中的 `get_split`（第 32 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
get_split(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取某只股票或股票列表在一段时间内的拆分情况（包含起止日期，以股权登记日为查询基准），如未指定日期，则默认所有。目前仅支持中国市场。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可输入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，默认返回全部

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期 ，默认返回全部

**`market`** — `str, optional`

默认是中国内地市场('cn')。cn-中国内地市场，hk-中国香港市场

## 返回

pandas.DataFrame
单合约查询以 ex_dividend_date 为索引，order_book_id 保留为数据列；多合约查询以 (order_book_id, ex_dividend_date) 为索引。
索引项说明：ex_dividend_date（pandas.Timestamp, 除权除息日，该天股票的价格会因为拆分而进行调整）。
包含以下数据列：

- book_closure_date : pandas.Timestamp, 股权登记日

- split_coefficient_from : float, 拆分因子（拆分前）

- split_coefficient_to : float, 拆分因子（拆分后）

- payable_date : pandas.Timestamp, 送转股上市日

- cum_factor : float, 累计复权因子（拆分）

- rice_create_tm : pandas.Timestamp, 米筐入库时间

## 示例

获取平安银行 2010-01-04 到 当天之间的拆分信息：

```pycon
>>> get_split('000001.XSHE', start_date='20100104', end_date='20140104')
book_closure_date order_book_id payable_date split_coefficient_from split_coefficient_to cum_factor
ex_dividend_date
2013-06-20 2013-06-19 000001.XSHE 2013-06-20 10 16.0 1.6
```
