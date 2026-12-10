# Python API 索引

由 SDK 源码签名和 docstring 离线生成，随 Skill 发布；使用时无需初始化或下载。

## 通用行情、资产与交易日历

[模块索引](api/generic-api/index.md)（22 个接口）

| API | 用途 |
| --- | --- |
| [all_instruments](api/generic-api/all_instruments.md) | 获取某个国家市场的所有合约信息。 |
| [instruments](api/generic-api/instruments.md) | 获取某个国家市场内一个或多个合约最新的详细信息。 |
| [id_convert](api/generic-api/id_convert.md) | 将交易所和其他平台的股票代码转换成米筐的标准合约代码，目前仅支持 A 股、期货和期权代码转换。 |
| [get_price](api/generic-api/get_price.md) | 获取指定合约或合约列表的行情数据（包含起止日期，周线、日线、分钟线和tick）。 |
| [get_auction_info](api/generic-api/get_auction_info.md) | 获取科创板、创业板等股票合约盘后固定价格交易信息，可获取历史和实时 |
| [get_ticks](api/generic-api/get_ticks.md) | 获取当日给定合约的 level1 快照行情，无法获取历史，获取历史请使用 get_price |
| [get_live_ticks](api/generic-api/get_live_ticks.md) | 获取当前交易日的股票、期货、期权、ETF、常见指数和上金所现货等合约的 level1 快照行情，无法获取历史。 |
| [get_open_auction_info](api/generic-api/get_open_auction_info.md) | 获取盘前集合竞价结束，交易所撮合后的 level 1 快照 |
| [current_minute](api/generic-api/current_minute.md) | 获取给定合约当日最新的1分钟 k 线 |
| [get_price_change_rate](api/generic-api/get_price_change_rate.md) | 获取指定标的的历史涨跌幅（基于后复权价格计算） |
| [current_snapshot](api/generic-api/current_snapshot.md) | 获取某一合约当前的 LEVEL1 行情快照，支持集合竞价数据获取。 |
| [get_trading_dates](api/generic-api/get_trading_dates.md) | 获取某个国家市场的交易日列表（起止日期加入判断）。 |
| [get_previous_trading_date](api/generic-api/get_previous_trading_date.md) | 返回指定日期之前的第 n 个交易日 |
| [get_next_trading_date](api/generic-api/get_next_trading_date.md) | 返回指定日期之后的第 n 个交易日 |
| [get_latest_trading_date](api/generic-api/get_latest_trading_date.md) | 获取最近一个交易日（若当天为交易日，则返回当天；若当天为节假日，则返回上一个交易日） |
| [get_trading_hours](api/generic-api/get_trading_hours.md) | 默认获取当前点国内市场合约字符串形式的连续竞价交易时间段。 |
| [get_trading_periods](api/generic-api/get_trading_periods.md) | 默认获取当前点国内市场合约字符串形式的连续竞价交易时间段。 |
| [get_yield_curve](api/generic-api/get_yield_curve.md) | 获取某个国家市场在一段时间内收益率曲线水平（包含起止日期）。 |
| [get_future_latest_trading_date](api/generic-api/get_future_latest_trading_date.md) | 获取当天的最近一个期货交易日（从夜盘的集合竞价开始算起，作为新的交易日；若当天为节假日，则返回下一个交易日） |
| [get_vwap](api/generic-api/get_vwap.md) | 获取日度成交量加权平均价格 |
| [is_data_ready](api/generic-api/is_data_ready.md) | 获取数据更新状态 |
| [get_symbol_change_info](api/generic-api/get_symbol_change_info.md) | 获取合约简称变更信息。 |

## A 股财务与股票数据

[模块索引](api/stock-mod/index.md)（55 个接口）

| API | 用途 |
| --- | --- |
| [get_pit_financials_ex](api/stock-mod/get_pit_financials_ex.md) | 查询季度财务信息(point-in-time 形式) |
| [current_performance](api/stock-mod/current_performance.md) | 查询财务快报数据 |
| [performance_forecast](api/stock-mod/performance_forecast.md) | 查询业绩预告数据 |
| [get_factor](api/stock-mod/get_factor.md) | 获取因子值 |
| [get_all_factor_names](api/stock-mod/get_all_factor_names.md) | 获取因子字段列表 |
| [get_share_transformation](api/stock-mod/get_share_transformation.md) | 查询股票因代码变更或并购等情况更换了股票代码的信息 |
| [sector](api/stock-mod/sector.md) | 获得属于某一板块的所有股票列表。 |
| [industry](api/stock-mod/industry.md) | 获得属于某一行业的所有股票列表。 |
| [get_concept_list](api/stock-mod/get_concept_list.md) | 获得股票概念列表。 |
| [get_concept](api/stock-mod/get_concept.md) | 获取所选概念对应股票列表 |
| [get_stock_concept](api/stock-mod/get_stock_concept.md) | 获取单支或多支股票所对应的所有概念标签 |
| [get_industry_mapping](api/stock-mod/get_industry_mapping.md) | 通过传入分类依据，获得对应的一二三级行业代码和名称 |
| [get_industry](api/stock-mod/get_industry.md) | 获取某行业的股票列表 |
| [get_industry_change](api/stock-mod/get_industry_change.md) | 获取某行业的股票纳入剔除日期 |
| [get_instrument_industry](api/stock-mod/get_instrument_industry.md) | 获取股票的指定行业分类 |
| [get_turnover_rate](api/stock-mod/get_turnover_rate.md) | 获取历史换手率 |
| [get_dividend_info](api/stock-mod/get_dividend_info.md) | 获取某只股票在一段时间内的分红情况（包含起止日期）。如未指定日期，则默认所有。 |
| [get_dividend](api/stock-mod/get_dividend.md) | 获取某只股票或股票列表在一段时间内的现金分红情况（包含起止日期，以分红宣布日为查询基准）。如未指定日期，则默认所有。支持中国内地和香港市场。 |
| [get_dividend_amount](api/stock-mod/get_dividend_amount.md) | 获取股票历年分红总额数据。 |
| [get_split](api/stock-mod/get_split.md) | 获取某只股票或股票列表在一段时间内的拆分情况（包含起止日期，以股权登记日为查询基准），如未指定日期，则默认所有。目前仅支持中国市场。 |
| [get_ex_factor](api/stock-mod/get_ex_factor.md) | 获取某只股票在一段时间内的复权因子（包含起止日期，以除权除息日为查询基准）。如未指定日期，则默认所有。 |
| [is_suspended](api/stock-mod/is_suspended.md) | 判断某只股票在一段时间（包含起止日期）是否全天停牌。 |
| [is_st_stock](api/stock-mod/is_st_stock.md) | 判断一只或多只股票在一段时间（包含起止日期）内是否为 ST 股。 |
| [get_shares](api/stock-mod/get_shares.md) | 获取股票或者股票列表在一段时间内的股本数据（包含起止日期）。 |
| [get_main_shareholder](api/stock-mod/get_main_shareholder.md) | 获取 A 股主要股东构成及*持流通 A 股数量*比例、持股性质等信息，通常为前十位。 |
| [get_private_placement](api/stock-mod/get_private_placement.md) | 获取股票在一段时间内的定向增发信息（包含起止日期，以公告发布日为查询基准）。如未指定日期，则默认所有。 |
| [get_allotment](api/stock-mod/get_allotment.md) | 获取股票配股信息 |
| [get_block_trade](api/stock-mod/get_block_trade.md) | 获取大宗交易数据。 |
| [get_special_treatment_info](api/stock-mod/get_special_treatment_info.md) | 获取合约特殊处理状态信息。 |
| [get_status_change_reason](api/stock-mod/get_status_change_reason.md) | 获取股票状态变动原因 |
| [get_holder_number](api/stock-mod/get_holder_number.md) | 获取股东户数数据 |
| [get_abnormal_stocks](api/stock-mod/get_abnormal_stocks.md) | 获取龙虎榜每日明细数据 |
| [get_abnormal_stocks_detail](api/stock-mod/get_abnormal_stocks_detail.md) | 获取龙虎榜机构交易明细数据 |
| [get_buy_back](api/stock-mod/get_buy_back.md) | 获取回购数据 |
| [get_capital_flow](api/stock-mod/get_capital_flow.md) | 获取某只股票或股票列表的资金流入流出信息。目前仅支持中国市场。 |
| [current_capital_flow_minute](api/stock-mod/current_capital_flow_minute.md) | 获取最近的分钟资金流数据 |
| [get_securities_margin](api/stock-mod/get_securities_margin.md) | 获取融资融券信息。包括深证融资融券数据以及上证融资融券数据情况。既包括个股数据，也包括市场整体数据。需要注意，融资融券的开始日期为 2010 年 3 月 31 日;根据交易所的原始数据，上交所个股跟整个市场的输出信息列表不一致，个股没有融券余量金额跟融资融券余额两项, 而深交所个股跟整个市场的输出信息列表一致。 |
| [get_margin_stocks](api/stock-mod/get_margin_stocks.md) | 获取某个日期深证、上证融资融券股票列表。 |
| [get_eligible_securities_margin](api/stock-mod/get_eligible_securities_margin.md) | 获取某个日期深证、上证融资融券可充抵保证金证券信息。 |
| [get_margin_haircut](api/stock-mod/get_margin_haircut.md) | 获取可充抵保证金证券及折算率数据 |
| [get_margin_collateral_summary](api/stock-mod/get_margin_collateral_summary.md) | 获取融资融券担保品市场每日统计数据 |
| [get_margin_collateral_stocks](api/stock-mod/get_margin_collateral_stocks.md) | 获取融资融券担保股票每日统计 |
| [get_stock_connect](api/stock-mod/get_stock_connect.md) | 获取股票或者股票列表在一段时间内的在香港上市交易的持股情况。 |
| [current_stock_connect_quota](api/stock-mod/current_stock_connect_quota.md) | 获取沪深港通每日额度数据 |
| [get_stock_connect_quota](api/stock-mod/get_stock_connect_quota.md) | 获取沪深港通历史每日额度数据 |
| [get_incentive_plan](api/stock-mod/get_incentive_plan.md) | 获取合约股权激励数据 |
| [get_investor_ra](api/stock-mod/get_investor_ra.md) | 获取合约投资者关系活动数据 |
| [get_announcement](api/stock-mod/get_announcement.md) | 获取合约公司公告数据 |
| [get_audit_opinion](api/stock-mod/get_audit_opinion.md) | 获取财务报告审计意见 |
| [get_restricted_shares](api/stock-mod/get_restricted_shares.md) | 获取限售解禁明细数据 |
| [get_staff_count](api/stock-mod/get_staff_count.md) | 获取员工数量数据 |
| [get_leader_shares_change](api/stock-mod/get_leader_shares_change.md) | 获取高管持股变动数据 |
| [get_forecast_report_date](api/stock-mod/get_forecast_report_date.md) | 获取定期报告预约披露日 |
| [get_investor_qa](api/stock-mod/get_investor_qa.md) | 获取合约投资者问答数据 |
| [get_insider_trading](api/stock-mod/get_insider_trading.md) | 获取股东增减持计划数据 |

## 港股

[模块索引](api/stock-hk/index.md)（27 个接口）

| API | 用途 |
| --- | --- |
| [all_instruments](api/stock-hk/all_instruments.md) | 获取某个国家市场的所有合约信息。 |
| [instruments](api/stock-hk/instruments.md) | 获取某个国家市场内一个或多个合约最新的详细信息。 |
| [get_ex_factor](api/stock-hk/get_ex_factor.md) | 获取某只股票在一段时间内的复权因子（包含起止日期，以除权除息日为查询基准）。如未指定日期，则默认所有。 |
| [get_exchange_rate](api/stock-hk/get_exchange_rate.md) | 获取汇率信息 |
| [get_shares](api/stock-hk/get_shares.md) | 获取股票或者股票列表在一段时间内的股本数据（包含起止日期）。 |
| [is_suspended](api/stock-hk/is_suspended.md) | 判断某只股票在一段时间（包含起止日期）是否全天停牌。 |
| [get_industry](api/stock-hk/get_industry.md) | 获取某行业的股票列表 |
| [get_industry_change](api/stock-hk/get_industry_change.md) | 获取某行业的股票纳入剔除日期 |
| [get_instrument_industry](api/stock-hk/get_instrument_industry.md) | 获取股票的指定行业分类 |
| [get_industry_mapping](api/stock-hk/get_industry_mapping.md) | 通过传入分类依据，获得对应的一二三级行业代码和名称 |
| [get_turnover_rate](api/stock-hk/get_turnover_rate.md) | 获取历史换手率 |
| [get_dividend_info](api/stock-hk/get_dividend_info.md) | 获取某只股票在一段时间内的分红情况（包含起止日期）。如未指定日期，则默认所有。 |
| [get_dividend](api/stock-hk/get_dividend.md) | 获取某只股票或股票列表在一段时间内的现金分红情况（包含起止日期，以分红宣布日为查询基准）。如未指定日期，则默认所有。支持中国内地和香港市场。 |
| [get_distribution_in_specie](api/stock-hk/get_distribution_in_specie.md) | 获取港股实物分红数据 |
| [get_dividend_amount](api/stock-hk/get_dividend_amount.md) | 获取股票历年分红总额数据。 |
| [get_split](api/stock-hk/get_split.md) | 获取某只股票或股票列表在一段时间内的拆分情况（包含起止日期，以股权登记日为查询基准），如未指定日期，则默认所有。目前仅支持中国市场。 |
| [hk.get_southbound_eligible_secs](api/stock-hk/hk.get_southbound_eligible_secs.md) | 获取港股通成分股数据 |
| [hk.get_main_shareholder](api/stock-hk/hk.get_main_shareholder.md) | 获取港股主要股东数据。例如包括股东名称、持股比例、股东属性等信息。 |
| [get_share_transformation](api/stock-hk/get_share_transformation.md) | 查询股票因代码变更或并购等情况更换了股票代码的信息 |
| [get_price](api/stock-hk/get_price.md) | 获取指定合约或合约列表的行情数据（包含起止日期，周线、日线、分钟线和tick）。 |
| [get_pit_financials_ex](api/stock-hk/get_pit_financials_ex.md) | 查询季度财务信息(point-in-time 形式) |
| [hk.get_detailed_financial_items](api/stock-hk/hk.get_detailed_financial_items.md) | 查询财务细分项目(point-in-time 形式) |
| [hk.performance_forecast](api/stock-hk/hk.performance_forecast.md) | 查询港股业绩预告数据。 |
| [get_factor](api/stock-hk/get_factor.md) | 获取因子值 |
| [get_all_factor_names](api/stock-hk/get_all_factor_names.md) | 获取因子字段列表 |
| [hk.get_announcement](api/stock-hk/hk.get_announcement.md) | 获取港股公司公告数据，包括标题及正文链接 |
| [hk.get_stock_connect](api/stock-hk/hk.get_stock_connect.md) | 获取港股通持股信息 |

## 指数与场内 ETF

[模块索引](api/indices-mod/index.md)（7 个接口）

| API | 用途 |
| --- | --- |
| [index_indicator](api/indices-mod/index_indicator.md) | 获取指数每日估值指标。 |
| [index_components](api/indices-mod/index_components.md) | 获取指数成分 |
| [index_weights](api/indices-mod/index_weights.md) | 获取某一指数的历史构成以及权重。 |
| [index_weights_ex](api/indices-mod/index_weights_ex.md) | 获取某一指数的历史构成以及日度权重。 |
| [etf.get_components](api/indices-mod/etf.get_components.md) | 获取 ETF 申赎清单 |
| [etf.get_cash_components](api/indices-mod/etf.get_cash_components.md) | 获取 ETF 现金差额数据 |
| [etf.get_turnover_rate](api/indices-mod/etf.get_turnover_rate.md) | 获取ETF换手率 |

## 基金

[模块索引](api/fund-mod/index.md)（33 个接口）

| API | 用途 |
| --- | --- |
| [fund.instruments](api/fund-mod/fund.instruments.md) | 获取基金基础信息 |
| [fund.all_instruments](api/fund-mod/fund.all_instruments.md) | 获取所有公募基金信息 |
| [fund.get_transition_info](api/fund-mod/fund.get_transition_info.md) | 获取基金转型信息 |
| [fund.get_nav](api/fund-mod/fund.get_nav.md) | 获取基金净值信息 |
| [fund.get_transaction_status](api/fund-mod/fund.get_transaction_status.md) | 获取基金申购赎回相关信息 |
| [fund.get_credit_quality](api/fund-mod/fund.get_credit_quality.md) | 获取基金债券持仓投资信用评级信息 |
| [fund.get_split](api/fund-mod/fund.get_split.md) | 获取基金拆分信息 |
| [fund.get_dividend](api/fund-mod/fund.get_dividend.md) | 获取基金分红信息 |
| [fund.get_ratings](api/fund-mod/fund.get_ratings.md) | 获取基金评级信息 |
| [fund.get_units_change](api/fund-mod/fund.get_units_change.md) | 获取基金份额变动信息 |
| [fund.get_holder_structure](api/fund-mod/fund.get_holder_structure.md) | 获取基金持有人结构 |
| [fund.get_benchmark](api/fund-mod/fund.get_benchmark.md) | 获取基金基准 |
| [fund.get_financials](api/fund-mod/fund.get_financials.md) | 获取基金财务信息 |
| [fund.get_fee](api/fund-mod/fund.get_fee.md) | 获取基金费率信息 |
| [fund.get_benchmark_price](api/fund-mod/fund.get_benchmark_price.md) | 获取基金 benchmark 价格 |
| [fund.get_snapshot](api/fund-mod/fund.get_snapshot.md) | 获取基金的最新数据 |
| [fund.get_indicators](api/fund-mod/fund.get_indicators.md) | 获取基金衍生数据 |
| [fund.get_related_code](api/fund-mod/fund.get_related_code.md) | 获取分级基金的分级关系 |
| [fund.get_daily_units](api/fund-mod/fund.get_daily_units.md) | 获取基金份额信息 |
| [fund.get_holdings](api/fund-mod/fund.get_holdings.md) | 从指定日期回溯，获取最近的基金持仓信息。 |
| [fund.get_stock_change](api/fund-mod/fund.get_stock_change.md) | 获取基金报告期内重大股票持仓变动情况 |
| [fund.get_term_to_maturity](api/fund-mod/fund.get_term_to_maturity.md) | 获取货币型基金的持仓剩余期限 |
| [fund.get_bond_structure](api/fund-mod/fund.get_bond_structure.md) | 获取基金持仓中债券组合结构信息 |
| [fund.get_asset_allocation](api/fund-mod/fund.get_asset_allocation.md) | 获取基金资产配置 |
| [fund.get_industry_allocation](api/fund-mod/fund.get_industry_allocation.md) | 获取基金权益类持仓行业配置 |
| [fund.get_qdii_scope](api/fund-mod/fund.get_qdii_scope.md) | 获取QDII地区配置 |
| [fund.get_instrument_category](api/fund-mod/fund.get_instrument_category.md) | 获取合约所属风格分类 |
| [fund.get_category](api/fund-mod/fund.get_category.md) | 获取指定分类下所属基金列表 |
| [fund.get_category_mapping](api/fund-mod/fund.get_category_mapping.md) | 获取风格分类列表概览 |
| [fund.get_manager](api/fund-mod/fund.get_manager.md) | 获取指定基金的基金经理管理信息 |
| [fund.get_manager_info](api/fund-mod/fund.get_manager_info.md) | 获取基金经理背景信息 |
| [fund.get_manager_indicators](api/fund-mod/fund.get_manager_indicators.md) | 获取基金经理人的衍生数据 |
| [fund.get_manager_weight_info](api/fund-mod/fund.get_manager_weight_info.md) | 获取基金经理人在管产品权重信息 |

## 期货

[模块索引](api/futures-mod/index.md)（14 个接口）

| API | 用途 |
| --- | --- |
| [futures.get_dominant](api/futures-mod/futures.get_dominant.md) | 获取某一期货品种一段时间的主力合约列表。 |
| [futures.get_contracts](api/futures-mod/futures.get_contracts.md) | 获取指定期货品种在指定日期可交易的合约列表 |
| [futures.get_dominant_price](api/futures-mod/futures.get_dominant_price.md) | 获取期货主力连续合约行情数据。 |
| [futures.get_ex_factor](api/futures-mod/futures.get_ex_factor.md) | 获取期货主力连续合约复权因子数据。 |
| [futures.get_contract_multiplier](api/futures-mod/futures.get_contract_multiplier.md) | 获取期货品种的合约乘数。 |
| [futures.get_exchange_daily](api/futures-mod/futures.get_exchange_daily.md) | 获取期货交易所日线数据。 |
| [futures.get_continuous_contracts](api/futures-mod/futures.get_continuous_contracts.md) | 获取股指期货当月等连续合约。 |
| [futures.get_member_rank](api/futures-mod/futures.get_member_rank.md) | 获取期货一个或多个合约、品种的会员排名数据。 |
| [futures.get_warehouse_stocks](api/futures-mod/futures.get_warehouse_stocks.md) | 获取期货某品种的注册仓单数据。 |
| [futures.get_basis](api/futures-mod/futures.get_basis.md) | 获取股指期货每日升贴水数据。 |
| [futures.get_current_basis](api/futures-mod/futures.get_current_basis.md) | 获取股指期货实时升贴水数据。 |
| [futures.get_trading_parameters](api/futures-mod/futures.get_trading_parameters.md) | 获取期货保证金、手续费等交易参数信息。 |
| [futures.get_roll_yield](api/futures-mod/futures.get_roll_yield.md) | 获取商品期货展期收益率数据 |
| [futures.get_predicted_dividend_point](api/futures-mod/futures.get_predicted_dividend_point.md) | 获取股指期货分红点位预测数据 |

## 期权

[模块索引](api/options-mod/index.md)（7 个接口）

| API | 用途 |
| --- | --- |
| [options.get_contracts](api/options-mod/options.get_contracts.md) | 筛选期权合约 |
| [options.get_greeks](api/options-mod/options.get_greeks.md) | 获取期权风险指标 （基于 BS 模型计算） |
| [options.get_contract_property](api/options-mod/options.get_contract_property.md) | 获取 ETF 期权合约属性（时间序列） |
| [options.get_dominant_month](api/options-mod/options.get_dominant_month.md) | 获取期权主力月份 |
| [options.get_indicators](api/options-mod/options.get_indicators.md) | 获取期权衍生指标 |
| [options.get_member_rank](api/options-mod/options.get_member_rank.md) | 获取期权持仓排名 |
| [options.get_atm_iv](api/options-mod/options.get_atm_iv.md) | 获取平值期权IV |

## 可转债

[模块索引](api/convertible-mod/index.md)（19 个接口）

| API | 用途 |
| --- | --- |
| [convertible.all_instruments](api/convertible-mod/convertible.all_instruments.md) | 获取所有可转债基础信息,传入日期可筛选该日上市状态合约列表 |
| [convertible.instruments](api/convertible-mod/convertible.instruments.md) | 获取可转债合约基础信息。 |
| [convertible.get_conversion_price](api/convertible-mod/convertible.get_conversion_price.md) | 获取可转债合约一段时期的转股价变动。信息来源为交易所的可转债转股统计公告 |
| [convertible.get_conversion_info](api/convertible-mod/convertible.get_conversion_info.md) | 获取可转债合约一段时期的转股规模变动 |
| [convertible.get_call_info](api/convertible-mod/convertible.get_call_info.md) | 获取可转债合约一段时期的强制赎回信息 |
| [convertible.get_put_info](api/convertible-mod/convertible.get_put_info.md) | 获取可转债合约一段时期的持有人回售信息 |
| [convertible.get_cash_flow](api/convertible-mod/convertible.get_cash_flow.md) | 获取可转债合约的现金流数据 |
| [convertible.is_suspended](api/convertible-mod/convertible.is_suspended.md) | 判断某只可转债或列表在一段时间内是否全天停牌。若在查询期间内转债尚未上市，或已退市，函数则报错提示；若开始日期早于转债上市日期，则以转债上市日期作为开始日期 |
| [convertible.get_instrument_industry](api/convertible-mod/convertible.get_instrument_industry.md) | 获取某个日期转债所属的行业分类，**转债行业分类即为对应正股上市公司行业分类** |
| [convertible.get_industry](api/convertible-mod/convertible.get_industry.md) | 通过传入行业名称、行业指数代码或者行业代号，拿到指定行业的转债列表 |
| [convertible.get_accrued_interest_eod](api/convertible-mod/convertible.get_accrued_interest_eod.md) | 获取可转债应计利息数据，应计利息从转债起息日起算 |
| [convertible.get_call_announcement](api/convertible-mod/convertible.get_call_announcement.md) | 查询可转债赎回提示性公告数据，包含赎回和不赎回的信息 |
| [convertible.get_close_price](api/convertible-mod/convertible.get_close_price.md) | 查询可转债当日收盘价的全价和净价数据 |
| [convertible.get_allotment_info](api/convertible-mod/convertible.get_allotment_info.md) | 获取配债代码数据 |
| [convertible.get_indicators](api/convertible-mod/convertible.get_indicators.md) | 获取可转债衍生指标 |
| [convertible.get_credit_rating](api/convertible-mod/convertible.get_credit_rating.md) | 查询可转债债项评级数据 |
| [convertible.get_std_discount](api/convertible-mod/convertible.get_std_discount.md) | 查询可转债标准劵折算率 |
| [convertible.rating](api/convertible-mod/convertible.rating.md) | 按评级条件筛选可转债或发行主体。 |
| [convertible.get_latest_rating](api/convertible-mod/convertible.get_latest_rating.md) | 获取指定日期及之前，各债券在各评级机构的最新评级记录。 |

## 宏观经济

[模块索引](api/macro-economy/index.md)（26 个接口）

| API | 用途 |
| --- | --- |
| [econ.get_reserve_ratio](api/macro-economy/econ.get_reserve_ratio.md) | 获取存款准备金率 |
| [econ.get_money_supply](api/macro-economy/econ.get_money_supply.md) | 获取货币供应量信息 |
| [econ.get_factors](api/macro-economy/econ.get_factors.md) | 获取宏观因子数据。 |
| [econ.fiscal_indicators](api/macro-economy/econ.fiscal_indicators.md) | 获取财政/公告预算/社保基金指标数据 |
| [econ.trade_fx](api/macro-economy/econ.trade_fx.md) | 获取进出口/外汇/外债指标数据 |
| [econ.money_market_fixed_income](api/macro-economy/econ.money_market_fixed_income.md) | 获取利率/收益率曲线/公开市场指标数据 |
| [econ.invest_fixed_realestate](api/macro-economy/econ.invest_fixed_realestate.md) | 获取固定资产投资和房地产数据 |
| [econ.production_indicators](api/macro-economy/econ.production_indicators.md) | 获取 GDP/工业增加值/产值数据 |
| [econ.credit_financing](api/macro-economy/econ.credit_financing.md) | 获取货币信用 /社会融资/存贷款数据 |
| [econ.retail_indicators](api/macro-economy/econ.retail_indicators.md) | 获取消费与社零数据指标数据 |
| [econ.insurance_indicators](api/macro-economy/econ.insurance_indicators.md) | 获取保险指标数据 |
| [econ.price_indicators](api/macro-economy/econ.price_indicators.md) | 获取价格指标数据 |
| [econ.pmi_sentiment_targets](api/macro-economy/econ.pmi_sentiment_targets.md) | 获取景气与信心调查数据 |
| [econ.get_fixing_repo_rate](api/macro-economy/econ.get_fixing_repo_rate.md) | 获取回购定盘利率 |
| [econ.get_us_treasury_yield](api/macro-economy/econ.get_us_treasury_yield.md) | 获取美国国债收益率数据 |
| [econ.get_index](api/macro-economy/econ.get_index.md) | 获取行业指数类数据 |
| [econ.get_oil_price](api/macro-economy/econ.get_oil_price.md) | 获取汽柴油价格调整数据 |
| [econ.get_gold_reserves](api/macro-economy/econ.get_gold_reserves.md) | 获取黄金储备数据，单位为亿美元 |
| [econ.get_interbank_pledged_repo_rate](api/macro-economy/econ.get_interbank_pledged_repo_rate.md) | 获取银行间质押式回购加权利率 |
| [econ.get_cny_reference_rate](api/macro-economy/econ.get_cny_reference_rate.md) | 获取货币对汇率数据 |
| [econ.get_metal_etf_holding](api/macro-economy/econ.get_metal_etf_holding.md) | 获取金属 ETF 持仓数据 |
| [econ.get_cftc_position](api/macro-economy/econ.get_cftc_position.md) | 获取美国商品期货交易委员会持仓数据 |
| [econ.get_cme_report](api/macro-economy/econ.get_cme_report.md) | 获取芝加哥商业交易所成交量和持仓数据 |
| [econ.get_lme_inventory](api/macro-economy/econ.get_lme_inventory.md) | 获取伦敦金属交易所库存数据 |
| [econ.get_house_price_index](api/macro-economy/econ.get_house_price_index.md) | 获取新房价指数因子数据 |
| [econ.get_hk_interbank_offered_rate](api/macro-economy/econ.get_hk_interbank_offered_rate.md) | 获取银行同业拆借利率数据 |

## 一致预期、新闻与 ESG

[模块索引](api/alternative-data/index.md)（12 个接口）

| API | 用途 |
| --- | --- |
| [consensus.get_comp_indicators](api/alternative-data/consensus.get_comp_indicators.md) | 获取个股一致预期数据 |
| [consensus.get_indicator](api/alternative-data/consensus.get_indicator.md) | 获取个股盈利预测综合指标 |
| [consensus.get_price](api/alternative-data/consensus.get_price.md) | 获取个股预测股价数据 |
| [consensus.get_industry_rating](api/alternative-data/consensus.get_industry_rating.md) | 获取行业评级数据 |
| [consensus.get_market_estimate](api/alternative-data/consensus.get_market_estimate.md) | 获取今日投资的机构预测大势表 |
| [consensus.get_security_change](api/alternative-data/consensus.get_security_change.md) | 获取机构报告统计周期内个股调整明细数据 |
| [consensus.get_expect_appr_exceed](api/alternative-data/consensus.get_expect_appr_exceed.md) | 查询个股超预期鉴定数据 |
| [consensus.get_expect_prob](api/alternative-data/consensus.get_expect_prob.md) | 查询个股可能超预期数据，包含超预期和低于预期数据 |
| [consensus.get_factor](api/alternative-data/consensus.get_factor.md) | 查询个股一致预期因子库数据，包含情绪因子、基础财务因子、成长因子与估值因子等 |
| [consensus.get_analyst_momentum](api/alternative-data/consensus.get_analyst_momentum.md) | 获取一致预期分析师动能数据 |
| [news.get_stock_news](api/alternative-data/news.get_stock_news.md) | 获取个股新闻情绪指标 |
| [esg.get_rating](api/alternative-data/esg.get_rating.md) | 获取个股 ESG 评价数据 |

## 风险因子 API

[模块索引](api/risk-factors-mod/index.md)（7 个接口）

| API | 用途 |
| --- | --- |
| [get_factor_exposure](api/risk-factors-mod/get_factor_exposure.md) | 获取一组股票的因子暴露度 |
| [get_descriptor_exposure](api/risk-factors-mod/get_descriptor_exposure.md) | 获取一组股票的细分风格因子暴露度 |
| [get_stock_beta](api/risk-factors-mod/get_stock_beta.md) | 获取个股相对于某个基准的贝塔 |
| [get_factor_return](api/risk-factors-mod/get_factor_return.md) | 获取因子收益率 |
| [get_specific_return](api/risk-factors-mod/get_specific_return.md) | 获取个股特异收益率 |
| [get_factor_covariance](api/risk-factors-mod/get_factor_covariance.md) | 获取因子协方差矩阵 |
| [get_specific_risk](api/risk-factors-mod/get_specific_risk.md) | 获取一组股票的特异波动率 |

## 米筐特色指数 API

[模块索引](api/ricequant-index/index.md)（3 个接口）

| API | 用途 |
| --- | --- |
| [get_price](api/ricequant-index/get_price.md) | 获取指定合约或合约列表的行情数据（包含起止日期，周线、日线、分钟线和tick）。 |
| [index_components](api/ricequant-index/index_components.md) | 获取指数成分 |
| [index_weights](api/ricequant-index/index_weights.md) | 获取某一指数的历史构成以及权重。 |

## 现货

[模块索引](api/spot-goods/index.md)（1 个接口）

| API | 用途 |
| --- | --- |
| [get_spot_benchmark_price](api/spot-goods/get_spot_benchmark_price.md) | 获取上海黄金交易所基准价数据: 有早盘价和午盘价 |

## 回购与同业利率

[模块索引](api/repo/index.md)（1 个接口）

| API | 用途 |
| --- | --- |
| [get_interbank_offered_rate](api/repo/get_interbank_offered_rate.md) | 获取上海银行间同业拆放利率数据 |

## 账户信息与配额

[模块索引](api/manual/index.md)（2 个接口）

| API | 用途 |
| --- | --- |
| [rqdatac.info](api/manual/rqdatac.info.md) | 打印账户信息 |
| [rqdatac.user.get_quota](api/manual/rqdatac.user.get_quota.md) | 获取用户配额信息 |
