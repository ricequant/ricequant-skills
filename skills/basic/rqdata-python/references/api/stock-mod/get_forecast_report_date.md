# get_forecast_report_date

<a id="rqdata-API-get_forecast_report_date"></a>
<a id="rqdata-API-get_forecast_report_date-params"></a>
<a id="rqdata-API-get_forecast_report_date-return"></a>
<a id="rqdata-API-get_forecast_report_date-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/market_data.py` 中的 `get_forecast_report_date`（第 1180 行）。

相关资料：[财务指标口径](../../financial-conventions.md)

```python
get_forecast_report_date(order_book_ids, start_quarter, end_quarter, market='cn')
```

获取定期报告预约披露日

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`start_quarter`** — `str`

开始报告期

**`end_quarter`** — `str`

结束报告期

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 (order_book_id, quarter)。
索引项说明：order_book_id（str, 合约代码）；quarter（str, 报告期）。
包含以下数据列：

- info_date : pandas.Timestamp, 公告日期

- first_forecase_date : pandas.Timestamp, 首次预约日

- first_change_date : pandas.Timestamp, 首次变更日

- second_change_date : pandas.Timestamp, 二次变更日

- third_change_date : pandas.Timestamp, 三次变更日

- auctual_info_date : pandas.Timestamp, 实际披露日

## 示例

获取 000001.XSHE 指定报告期对应的预约披露日

```pycon
>>> rqdatac.get_forecast_report_date(order_book_ids='000001.XSHE' , start_quarter='2024q1',end_quarter='2025q1', market='cn')
                    info_date first_forecast_date first_change_date second_change_date third_change_date actual_info_date rice_create_tm
order_book_id quarter
000001.XSHE 2024q1 2024-03-31 2024-04-20 NaT None None 2024-04-20 2025-08-11 14:54:56
            2024q2 2024-06-30 2024-08-16 NaT None None 2024-08-16 2025-08-11 14:57:35
```
