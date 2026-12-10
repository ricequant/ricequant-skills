# get_dividend_info

<a id="rqdata-API-get_dividend_info"></a>
<a id="rqdata-API-get_dividend_info-params"></a>
<a id="rqdata-API-get_dividend_info-return"></a>
<a id="rqdata-API-get_dividend_info-example"></a>

模块：港股。来源：`rqdatac/services/market_data.py` 中的 `get_dividend_info`（第 166 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
get_dividend_info(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取某只股票在一段时间内的分红情况（包含起止日期）。如未指定日期，则默认所有。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可输入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，不传入 start_date ,end_date 则 默认返回全部分红数据

**`market`** — `str, optional`

默认是中国市场('cn')，cn-中国内地市场，hk-中国香港市场

## 返回

pandas.DataFrame
单合约查询以 effective_date 为索引，order_book_id 保留为数据列；多合约查询以 (order_book_id, effective_date) 为索引。
索引项说明：effective_date（pandas.Timestamp, 常规分红对应的有效财政季度；特殊分红则对应股权登记日）。
包含以下数据列：

- info_date : pandas.Timestamp, 公布日期

- dividend_type : str, 是否分红及具体分红形式:
  transferred share 代表转增股份；bonus share 代表赠送股份；cash 为现金；cash and share 代表现金、转增股和送股都有涉及。

- ex_dividend_date : pandas.Timestamp, 除权除息日，该天股票的价格会因为分红而进行调整

- dividend_bonus_share : float, 送股比例(10送X) (仅限A股)

- dividend_transferred_share : float, 转增股比例(10转增X) (仅限A股)

- dividend_cash_before_tax : float, 派现(含税10派X元)(人民币) (仅限A股)

- special_dividend : bool, 是否为特殊分红 (仅限A股)

- dividend_base : float, 分红基数（股）(仅限A股)

- if_dividend : str, 当前报告期内是否有分红方案(仅限A股)

- proposal_announcement_date : pandas.Timestamp, 分红预案公告日 (仅限A股)

- event_procedure : str, 分红事件进程(仅限A股)

- period : str, 股息期间(仅限港股)

- payable_date : pandas.Timestamp, 股息应付日(仅限港股)

- rice_create_tm : pandas.Timestamp, 米筐数据入库时间

- order_book_id : str, 合约代码；单合约查询时作为数据列返回

## 示例

获取平安银行 20240101 ~ 20260101 的分红信息：

```pycon
>>> get_dividend_info('000001.XSHE', 20240101, 20260101)
               order_book_id  info_date ex_dividend_date  dividend_bonus_share  dividend_transferred_share  dividend_cash_before_tax dividend_type  sequence_num  special_dividend      rice_create_tm
effective_date
2024-06-30       000001.XSHE 2024-09-26       2024-10-10                   NaN                         NaN                      2.46     cash only             1             False 2026-01-13 09:27:07
2024-12-31       000001.XSHE 2025-06-05       2025-06-12                   NaN                         NaN                      3.62     cash only             1             False 2026-01-13 09:27:07
2025-06-30       000001.XSHE 2025-09-30       2025-10-15                   NaN                         NaN                      2.36     cash only             1             False 2026-01-13 09:27:07
2025-12-31       000001.XSHE 2026-06-05       2026-06-12                   NaN                         NaN                      3.60     cash only             1             False 2026-06-05 08:13:27
```

获取腾讯 20230101 ~ 20260101 的分红信息：

```pycon
>>> get_dividend_info('00700.XHKG', 20230101, 20260101, market='hk')
                info_date ex_dividend_date period dividend_type payable_date order_book_id      rice_create_tm
effective_date
2023-12-31     2024-03-20       2024-05-17     年度            派息   2024-05-31    00700.XHKG 2026-08-03 16:29:18
2024-12-31     2025-03-19       2025-05-16     年度            派息   2025-05-30    00700.XHKG 2026-08-03 16:29:18
2025-12-31     2026-03-18       2026-05-15     年度            派息   2026-06-01    00700.XHKG 2026-08-03 16:29:18
```
