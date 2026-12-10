# 港股

[全部 API](../../api-index.md)

| API | 用途 |
| --- | --- |
| [all_instruments](all_instruments.md) | 获取某个国家市场的所有合约信息。 |
| [instruments](instruments.md) | 获取某个国家市场内一个或多个合约最新的详细信息。 |
| [get_ex_factor](get_ex_factor.md) | 获取某只股票在一段时间内的复权因子（包含起止日期，以除权除息日为查询基准）。如未指定日期，则默认所有。 |
| [get_exchange_rate](get_exchange_rate.md) | 获取汇率信息 |
| [get_shares](get_shares.md) | 获取股票或者股票列表在一段时间内的股本数据（包含起止日期）。 |
| [is_suspended](is_suspended.md) | 判断某只股票在一段时间（包含起止日期）是否全天停牌。 |
| [get_industry](get_industry.md) | 获取某行业的股票列表 |
| [get_industry_change](get_industry_change.md) | 获取某行业的股票纳入剔除日期 |
| [get_instrument_industry](get_instrument_industry.md) | 获取股票的指定行业分类 |
| [get_industry_mapping](get_industry_mapping.md) | 通过传入分类依据，获得对应的一二三级行业代码和名称 |
| [get_turnover_rate](get_turnover_rate.md) | 获取历史换手率 |
| [get_dividend_info](get_dividend_info.md) | 获取某只股票在一段时间内的分红情况（包含起止日期）。如未指定日期，则默认所有。 |
| [get_dividend](get_dividend.md) | 获取某只股票或股票列表在一段时间内的现金分红情况（包含起止日期，以分红宣布日为查询基准）。如未指定日期，则默认所有。支持中国内地和香港市场。 |
| [get_distribution_in_specie](get_distribution_in_specie.md) | 获取港股实物分红数据 |
| [get_dividend_amount](get_dividend_amount.md) | 获取股票历年分红总额数据。 |
| [get_split](get_split.md) | 获取某只股票或股票列表在一段时间内的拆分情况（包含起止日期，以股权登记日为查询基准），如未指定日期，则默认所有。目前仅支持中国市场。 |
| [hk.get_southbound_eligible_secs](hk.get_southbound_eligible_secs.md) | 获取港股通成分股数据 |
| [hk.get_main_shareholder](hk.get_main_shareholder.md) | 获取港股主要股东数据。例如包括股东名称、持股比例、股东属性等信息。 |
| [get_share_transformation](get_share_transformation.md) | 查询股票因代码变更或并购等情况更换了股票代码的信息 |
| [get_price](get_price.md) | 获取指定合约或合约列表的行情数据（包含起止日期，周线、日线、分钟线和tick）。 |
| [get_pit_financials_ex](get_pit_financials_ex.md) | 查询季度财务信息(point-in-time 形式) |
| [hk.get_detailed_financial_items](hk.get_detailed_financial_items.md) | 查询财务细分项目(point-in-time 形式) |
| [hk.performance_forecast](hk.performance_forecast.md) | 查询港股业绩预告数据。 |
| [get_factor](get_factor.md) | 获取因子值 |
| [get_all_factor_names](get_all_factor_names.md) | 获取因子字段列表 |
| [hk.get_announcement](hk.get_announcement.md) | 获取港股公司公告数据，包括标题及正文链接 |
| [hk.get_stock_connect](hk.get_stock_connect.md) | 获取港股通持股信息 |
