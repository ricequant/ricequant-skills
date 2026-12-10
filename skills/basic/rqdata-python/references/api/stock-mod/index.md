# A 股财务与股票数据

[全部 API](../../api-index.md)

| API | 用途 |
| --- | --- |
| [get_pit_financials_ex](get_pit_financials_ex.md) | 查询季度财务信息(point-in-time 形式) |
| [current_performance](current_performance.md) | 查询财务快报数据 |
| [performance_forecast](performance_forecast.md) | 查询业绩预告数据 |
| [get_factor](get_factor.md) | 获取因子值 |
| [get_all_factor_names](get_all_factor_names.md) | 获取因子字段列表 |
| [get_share_transformation](get_share_transformation.md) | 查询股票因代码变更或并购等情况更换了股票代码的信息 |
| [sector](sector.md) | 获得属于某一板块的所有股票列表。 |
| [industry](industry.md) | 获得属于某一行业的所有股票列表。 |
| [get_concept_list](get_concept_list.md) | 获得股票概念列表。 |
| [get_concept](get_concept.md) | 获取所选概念对应股票列表 |
| [get_stock_concept](get_stock_concept.md) | 获取单支或多支股票所对应的所有概念标签 |
| [get_industry_mapping](get_industry_mapping.md) | 通过传入分类依据，获得对应的一二三级行业代码和名称 |
| [get_industry](get_industry.md) | 获取某行业的股票列表 |
| [get_industry_change](get_industry_change.md) | 获取某行业的股票纳入剔除日期 |
| [get_instrument_industry](get_instrument_industry.md) | 获取股票的指定行业分类 |
| [get_turnover_rate](get_turnover_rate.md) | 获取历史换手率 |
| [get_dividend_info](get_dividend_info.md) | 获取某只股票在一段时间内的分红情况（包含起止日期）。如未指定日期，则默认所有。 |
| [get_dividend](get_dividend.md) | 获取某只股票或股票列表在一段时间内的现金分红情况（包含起止日期，以分红宣布日为查询基准）。如未指定日期，则默认所有。支持中国内地和香港市场。 |
| [get_dividend_amount](get_dividend_amount.md) | 获取股票历年分红总额数据。 |
| [get_split](get_split.md) | 获取某只股票或股票列表在一段时间内的拆分情况（包含起止日期，以股权登记日为查询基准），如未指定日期，则默认所有。目前仅支持中国市场。 |
| [get_ex_factor](get_ex_factor.md) | 获取某只股票在一段时间内的复权因子（包含起止日期，以除权除息日为查询基准）。如未指定日期，则默认所有。 |
| [is_suspended](is_suspended.md) | 判断某只股票在一段时间（包含起止日期）是否全天停牌。 |
| [is_st_stock](is_st_stock.md) | 判断一只或多只股票在一段时间（包含起止日期）内是否为 ST 股。 |
| [get_shares](get_shares.md) | 获取股票或者股票列表在一段时间内的股本数据（包含起止日期）。 |
| [get_main_shareholder](get_main_shareholder.md) | 获取 A 股主要股东构成及*持流通 A 股数量*比例、持股性质等信息，通常为前十位。 |
| [get_private_placement](get_private_placement.md) | 获取股票在一段时间内的定向增发信息（包含起止日期，以公告发布日为查询基准）。如未指定日期，则默认所有。 |
| [get_allotment](get_allotment.md) | 获取股票配股信息 |
| [get_block_trade](get_block_trade.md) | 获取大宗交易数据。 |
| [get_special_treatment_info](get_special_treatment_info.md) | 获取合约特殊处理状态信息。 |
| [get_status_change_reason](get_status_change_reason.md) | 获取股票状态变动原因 |
| [get_holder_number](get_holder_number.md) | 获取股东户数数据 |
| [get_abnormal_stocks](get_abnormal_stocks.md) | 获取龙虎榜每日明细数据 |
| [get_abnormal_stocks_detail](get_abnormal_stocks_detail.md) | 获取龙虎榜机构交易明细数据 |
| [get_buy_back](get_buy_back.md) | 获取回购数据 |
| [get_capital_flow](get_capital_flow.md) | 获取某只股票或股票列表的资金流入流出信息。目前仅支持中国市场。 |
| [current_capital_flow_minute](current_capital_flow_minute.md) | 获取最近的分钟资金流数据 |
| [get_securities_margin](get_securities_margin.md) | 获取融资融券信息。包括深证融资融券数据以及上证融资融券数据情况。既包括个股数据，也包括市场整体数据。需要注意，融资融券的开始日期为 2010 年 3 月 31 日;根据交易所的原始数据，上交所个股跟整个市场的输出信息列表不一致，个股没有融券余量金额跟融资融券余额两项, 而深交所个股跟整个市场的输出信息列表一致。 |
| [get_margin_stocks](get_margin_stocks.md) | 获取某个日期深证、上证融资融券股票列表。 |
| [get_eligible_securities_margin](get_eligible_securities_margin.md) | 获取某个日期深证、上证融资融券可充抵保证金证券信息。 |
| [get_margin_haircut](get_margin_haircut.md) | 获取可充抵保证金证券及折算率数据 |
| [get_margin_collateral_summary](get_margin_collateral_summary.md) | 获取融资融券担保品市场每日统计数据 |
| [get_margin_collateral_stocks](get_margin_collateral_stocks.md) | 获取融资融券担保股票每日统计 |
| [get_stock_connect](get_stock_connect.md) | 获取股票或者股票列表在一段时间内的在香港上市交易的持股情况。 |
| [current_stock_connect_quota](current_stock_connect_quota.md) | 获取沪深港通每日额度数据 |
| [get_stock_connect_quota](get_stock_connect_quota.md) | 获取沪深港通历史每日额度数据 |
| [get_incentive_plan](get_incentive_plan.md) | 获取合约股权激励数据 |
| [get_investor_ra](get_investor_ra.md) | 获取合约投资者关系活动数据 |
| [get_announcement](get_announcement.md) | 获取合约公司公告数据 |
| [get_audit_opinion](get_audit_opinion.md) | 获取财务报告审计意见 |
| [get_restricted_shares](get_restricted_shares.md) | 获取限售解禁明细数据 |
| [get_staff_count](get_staff_count.md) | 获取员工数量数据 |
| [get_leader_shares_change](get_leader_shares_change.md) | 获取高管持股变动数据 |
| [get_forecast_report_date](get_forecast_report_date.md) | 获取定期报告预约披露日 |
| [get_investor_qa](get_investor_qa.md) | 获取合约投资者问答数据 |
| [get_insider_trading](get_insider_trading.md) | 获取股东增减持计划数据 |
