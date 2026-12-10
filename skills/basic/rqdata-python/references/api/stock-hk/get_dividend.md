# get_dividend

<a id="rqdata-API-get_dividend"></a>
<a id="rqdata-API-get_dividend-params"></a>
<a id="rqdata-API-financial-tip"></a>
<a id="rqdata-API-get_dividend-return"></a>
<a id="rqdata-API-get_dividend-example"></a>

模块：港股。来源：`rqdatac/services/market_data.py` 中的 `get_dividend`（第 94 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
get_dividend(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取某只股票或股票列表在一段时间内的现金分红情况（包含起止日期，以分红宣布日为查询基准）。如未指定日期，则默认所有。支持中国内地和香港市场。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可输入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，不传入 start_date ,end_date 则 默认返回全部分红数据

**`market`** — `str, optional`

默认是中国内地市场('cn')。cn-中国内地市场，hk-中国香港市场

## 返回

pandas.DataFrame | None
以 (order_book_id, declaration_announcement_date) 为索引；无数据时返回 None。
索引项说明：declaration_announcement_date（pandas.Timestamp, 分红宣布日，上市公司一般会提前一段时间公布未来的分红派息事件）。
包含以下数据列：

- book_closure_date : pandas.Timestamp, 股权登记日

- dividend_cash_before_tax : float, 税前分红

- ex_dividend_date : pandas.Timestamp, 除权除息日，该天股票的价格会因为分红而进行调整

- payable_date : pandas.Timestamp, 分红到帐日，这一天最终分红的现金会到账

- round_lot : float, 分红最小单位，例如：10 代表每 10 股派发 dividend_cash_before_tax 单位的税前现金

- advance_date : pandas.Timestamp, 股东会日期

- quarter : str, 报告期

- rice_create_tm : pandas.Timestamp, 米筐入库时间

## 示例

获取平安银行 2013-01-04 到 2014-01-06 的现金分红数据：

```pycon
>>> get_dividend('000001.XSHE', start_date='20130104', end_date='20140106')
                                             dividend_cash_before_tax book_closure_date ex_dividend_date payable_date  round_lot advance_date quarter
order_book_id declaration_announcement_date
000001.XSHE   2013-06-14                                          1.7        2013-06-19       2013-06-20   2013-06-20       10.0   2013-03-08  2012q4
```
