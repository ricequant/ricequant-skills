# get_dividend_amount

<a id="rqdata-API-get_dividend_amount"></a>
<a id="rqdata-API-get_dividend_amount-params"></a>
<a id="rqdata-API-get_dividend_amount-return"></a>
<a id="rqdata-API-get_dividend_amount-example"></a>

模块：港股。来源：`rqdatac/services/market_data.py` 中的 `get_dividend_amount`（第 253 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
get_dividend_amount(order_book_ids, start_quarter=None, end_quarter=None, date=None, market='cn')
```

获取股票历年分红总额数据。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可输入 order_book_id, order_book_id list

**`start_quarter`** — `str, optional`

起始报告期，默认返回全部。
传入样例'2023q4'期

**`end_quarter`** — `str, optional`

截止报告期，默认返回全部。
传入样例'2023q4'期

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询日期，默认值为当前最新日期

**`market`** — `str, optional`

默认是中国内地市场('cn')。cn-中国内地市场，hk-中国香港市场

## 返回

pandas.DataFrame
索引为 (order_book_id, quarter)。
索引项说明：quarter（str, 报告期）；order_book_id（str, 合约代码,index level 0）。
包含以下数据列：

- event_procedure : str, 事件进程。预案，决案，方案实施

- info_date : pandas.Timestamp, 公告日期

- amount : float, 分红总额

- period : str, 股息期间(仅限港股)

- payable_date : pandas.Timestamp, 股息应付日(仅限港股)

- ex_dividend_date : pandas.Timestamp, 除权除息日(仅限港股)

## 示例

获取平安银行 有史以来现金分红总额数据：

```pycon
>>> get_dividend_amount('000001.XSHE', '2024q4', '2025q4', 20251231)
                      event_procedure  info_date        amount      rice_create_tm
order_book_id quarter
000001.XSHE   2024q4               预案 2025-03-15  7.025000e+09 2025-03-14 20:14:03
              2024q4               决案 2025-05-24  7.025000e+09 2025-05-24 08:14:12
              2024q4             方案实施 2025-06-05  7.025000e+09 2025-06-04 20:14:02
              2025q2               预案 2025-08-23  4.580000e+09 2025-08-22 20:15:05
              2025q2             方案实施 2025-09-30  4.580000e+09 2025-09-30 08:13:54
```

获取腾讯 2022q4 ~ 2025q4 的现金分红总额数据：

```pycon
>>> get_dividend_amount('00700.XHKG', '2022q4', '2025q4', 20251231, market='hk')
                       info_date   end_date event_procedure period ex_dividend_date payable_date        amount      rice_create_tm
order_book_id quarter
00700.XHKG    2022q4  2023-03-22 2022-12-31            方案实施     年度       2023-05-19   2023-06-05  2.294700e+10 2026-08-03 16:29:10
              2023q4  2024-03-20 2023-12-31            方案实施     年度       2024-05-17   2024-05-31  3.200000e+10 2026-08-03 16:29:10
              2024q4  2025-03-19 2024-12-31            方案实施     年度       2025-05-16   2025-05-30  4.100000e+10 2026-08-03 16:29:10
```
