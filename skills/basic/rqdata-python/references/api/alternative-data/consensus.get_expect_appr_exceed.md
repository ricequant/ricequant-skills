# consensus.get_expect_appr_exceed

<a id="rqdata-API-get_expect_appr_exceed"></a>
<a id="rqdata-API-get_expect_appr_exceed-params"></a>
<a id="rqdata-API-get_expect_appr_exceed-return"></a>
<a id="rqdata-API-get_expect_appr_exceed-example"></a>

模块：一致预期、新闻与 ESG。来源：`rqdatac/services/consensus.py` 中的 `get_expect_appr_exceed`（第 781 行）。

```python
consensus.get_expect_appr_exceed(order_book_ids, start_date=None, end_date=None, report_year=None, report_periods=None, report_types=None, appraisal_results=None)
```

查询个股超预期鉴定数据

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

起始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`report_year`** — `str, optional`

默认返回全部，比如填入'2021'

**`report_periods`** — `str | list[str], optional`

默认返回全部
q1  一季度
q2  半年度
q3  三季度
q4  年度

**`report_types`** — `str | list[str], optional`

默认返回全部
financial_reports 财务定期报告
performance_forecast 业绩预告
current_performance 业绩快报

**`appraisal_results`** — `str | list[str], optional`

默认返回全部
exceed 超预期
below 低于预期

## 返回

pandas.DataFrame
索引为 (order_book_id, date)。
包含以下数据列：

- report_year : int, 报告年度

- report_period : str, 报告时段

- report_type : str, 业绩报告类型

- appraisal_result : str, 鉴定结果
    exceed 超预期
    below 低于预期

- info_date : pandas.Timestamp, 业绩报告公布日

- forecast_profit_max : float, 业绩预告净利润上限

- forecast_profit_min : float, 业绩预告净利润下限

- forecast_profit : float, 业绩预告净利润

- adjust_con_profit : float, 调整后一致预期净利润

- appraisal_date : pandas.Timestamp, 鉴定日

- appraisal_standard : int, 鉴定标准
    1 报表发布日鉴定
    2 报表发布周期鉴定

- con_cal_date : pandas.Timestamp, 一致预期计算日

- con_profit : float, 一致预期净利润

- profit_ex_rate : float, 业绩超预期幅度

## 示例

获取近 2023 年 4 月 000001.XSHG 的超预期鉴定数据

```pycon
>>> rqdatac.consensus.get_expect_appr_exceed(['000001.XSHE'],start_date=20230401,end_date=20230430,report_year=None,report_periods=None,report_types=None,appraisal_results=None)
```

report_year report_period        report_type appraisal_result  info_date forecast_profit_max forecast_profit_min forecast_profit adjust_con_profit appraisal_date  appraisal_standard con_calc_date        con_profit profit_ex_rate
order_book_id date
000001.XSHE   2023-04-25         2023            q1  financial_reports            below 2023-04-25                None                None            None  52466684210.5263     2023-04-25                   1    2023-04-24  53667978389.5961        -0.0224
000001.XSHE   2023-04-25         2023            q1  financial_reports            below 2023-04-25                None                None            None  52466684210.5263     2023-04-25                   2    2023-03-31  53976575697.2556        -0.0280
