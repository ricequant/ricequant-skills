# consensus.get_expect_prob

<a id="rqdata-API-get_expect_prob"></a>
<a id="rqdata-API-get_expect_prob-params"></a>
<a id="rqdata-API-get_expect_prob-return"></a>
<a id="rqdata-API-get_expect_prob-example"></a>

模块：一致预期、新闻与 ESG。来源：`rqdatac/services/consensus.py` 中的 `get_expect_prob`（第 892 行）。

相关资料：[一致预期指标字段](../../factors/consensus-fields.md)

```python
consensus.get_expect_prob(order_book_ids, expect_prob, start_date=None, end_date=None)
```

查询个股可能超预期数据，包含超预期和低于预期数据

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`expect_prob`** — `str`

可能性，'below' 低于预期，'exceed' 超预期

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

起始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

## 返回

pandas.DataFrame
索引为 (order_book_id, date)。
包含以下字段：

- report_year : str, 报告年度

- report_period : str, 报告时段
    103  一季度 q1
    106  半年度 q2
    109  三季度 q3
    112  年度 q4

- info_classification : int, 预期类别代码（详见独立的一致预期字段目录）

- institute : str, 研究机构简称

- info_summary : str, 超/低预期信息简述

- report_date : pandas.Timestamp, 本次研究报告撰写日

- title : str, 本次研报标题

- author : str, 本次研报作者

- est_profit : float, 本次研报预测净利润

- report_date_last : pandas.Timestamp, 上次研究报告撰写日

- title_last : str, 上次研报标题

- est_profit_last : float, 上次研报预测净利润

- info_date : pandas.Timestamp, 本次业绩报告日

- report_type : str, 本次业绩报告类型
    0 财务定期报告 financial_reports
    1 业绩预告 performance_forecast
    2 业绩快报 current_performance

- forecast_profit_max : float, 本次业绩预告上限净利润

- forecast_profit_min : float, 本次业绩预告下限净利润

- profit : float, 本次业绩报告净利润（适用类型：0,2）

- profit_q : float, 本次业绩报告净利润（单季度，适用类型：0,2）

- forecast_profit_growth_limit : float, 本次业绩预告净利润同比增速上下限

- profit_growth : float, 本次业绩报告净利润同比增速

- forecast_profit_growth_limit_q : float, 本次业绩预告净利润同比增速上下限（单季度）

- profit_growth_q : float, 本次业绩报告净利润同比增速（单季度）

- fin_report_date_last : pandas.Timestamp, 上次业绩报告公告日

- fin_report_type_last : int, 上次业绩报告类型

- forecast_profit_max_last : float, 上次业绩预告上限净利润

- forecast_profit_min_last : float, 上次业绩预告下限净利润

- profit_last : float, 上次业绩快报净利润

- con_calc_date : pandas.Timestamp, 本次一致预期计算日

- con_profit : float, 本次一致预期净利润

- con_calc_date_last : pandas.Timestamp, 上次一致预期计算日

- con_profit_last : float, 上次一致预期净利润

- con_profit_q_last : float, 上次一致预期净利润（单季度）

- con_profit_growth_last : float, 上次一致预期净利润同比增速（年度）

- con_profit_growth_q_last : float, 上次一致预期净利润同比增速（单季度）

- expect_rate : float, 业绩上下调幅度或低于预期幅度

- rice_create_tm : pandas.Timestamp, 米筐入库时间

- create_tm : pandas.Timestamp, 数据商入库时间

指标字段及枚举值的完整说明参见独立的一致预期字段目录。

## 示例

获取 2025 年 12 月 18 日 000001.XSHG 低于预期的数据

```pycon
>>> rqdatac.consensus.get_expect_prob('000001.XSHG', expect_prob='below', start_date=20251218, end_date=20251218)
```

report_year report_period  info_classification       institute                                   info_summary  ... con_profit_gr_last con_profit_gr_q_last expect_rate      rice_create_tm           create_tm
order_book_id date                                                                                                                       ...
000001.XSHG   2025-12-18         2025            q4                 2101  Morgan Stanley  Morgan Stanley2025-12-18发布的报告下调了该股盈利预测,分析师：徐然  ...               None                 None     -0.0025 2025-12-20 04:58:37 2025-12-20 04:58:37
