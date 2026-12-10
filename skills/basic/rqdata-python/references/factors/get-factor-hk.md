# 港股因子目录

[因子资料入口](index.md) · [get_factor](../api/stock-hk/get_factor.md)

来源：[官方字段目录](https://www.ricequant.com/doc/sources/rqdata/python/stock-hk.md)。此处保存字段、说明及原表公式；支持范围以 API 为准。

##### 三大报表基础会计科目 {#basic_accounting_fields}

<br/>

此处均以中国会计准则作为基准，将来源各异的财务数据归一至中国会计准则框架下。目前仅提供以下字段最近 9 期的 TTM 数据，并以 \_ttm_n 后缀的方式在原有基础字段上进行拓展（对于来自利润表和现金流量表的数据 TTM 为滚动加和，来自资产负债表的数据 TTM 为滚动求平均）。
| 字段 | 中文名
|-----|-----|
| profit_before_tax | 利润总额 |
| operating_revenue | 营业收入 |
| net_profit | 净利润|
| net_profit_parent_company | 归属于母公司所有者的净利润|
| intangible_asset_amortization | 无形资产摊销|
| basic_earnings_per_share | 每股基本|
| fully_diluted_earnings_per_share | 每股摊薄盈利|
| financing_interest_income | 利息收入（财务费用）|
| financing_interest_expense | 利息支出（财务费用）|
| exchange_rate_change_effect | 汇率变动对现金的影响|
| cash_equivalent_increase | 现金及现金等价物净增加额（来源现金流量表主表）|
| begin_period_cash_equivalent | 期初现金及现金等价物余额|
| end_period_cash_equivalent | 期末现金及现金等价物余额|
| cash_flow_from_operating_activities| 经营活动产生的现金流量净额|
| cash_flow_from_investing_activities| 投资活动产生的现金流量净额|
| cash_flow_from_financing_activities| 筹资活动产生的现金流量净额|
| total_assets | 总资产|
| accts_payable | 应付账款|
| paid_in_capital | 实收资本|
| cash_equivalent | 货币现金|
| deferred_income_tax_assets | 递延所得税资产|
| equity_parent_company | 归属于母公司所有者权益合计|

<br/>

##### 财务衍生指标因子{#financial_indicators}

<br/>

###### 估值有关指标 {#financial_indicators-value}

| 字段                               | 中文名           | 说明                                                                            | 公式                                                            |
|-----|-----|-----|-----|
| hk_share_market_val                | 港股市值         | 港股市值 = 已上市港股股数 \* 港股未复权收盘价 此处股本采用 PIT 处理方式         | total_hk \* close                                               |
| hk_share_market_val_in_circulation | 港股流通市值     | 港股流通市值 = 可在港股交易的股数 \* 港股未复权收盘价 此处股本采用 PIT 处理方式 | total_hk1 \* close                                              |
| hk_total_market_val                | 港股总市值       | 总市值 = 总股本 \* 港股未复权收盘价 此处股本采用 PIT 处理方式                   | total \* close                                                  |
| pe_ratio_ttm                       | 市盈率ttm        | 总市值/归母公司净利润ttm                                                        | hk_total_market_val/ net_profit_parent_company_ttm_0            |
| pb_ratio_ttm                       | 市净率 ttm       | 总市值 / 归属母公司股东权益合计 ttm                                             | hk_total_market_val/ equity_parent_company_ttm_0                |
| ps_ratio_ttm                       | 市销率 ttm       | 总市值 / 营利收入 ttm                                                           | hk_total_market_val / operating_revenue_ttm_0                   |
| pcf_ratio_ttm                      | 市现率\_经营 ttm | 总市值 / 经营活动产生的现金流量净额 ttm                                         | hk_total_market_val / cash_flow_from_operating_activities_ttm_0 |
| dividend_yield_ttm                 | 股息率 ttm       | 最近四个季度包含的除权除息日的派现(含税10派X元)(人民币)之和/10 / 未复权收盘价   | dividend_ttm / close_price                                      |

###### 经营衍生指标 {#financial_indicators-operation}

| 字段                 | 中文名           | 说明                                                                                              | 公式                                                                                               |
|-----|-----|-----|-----|
| ebit_ttm             | 息税前利润 ttm   | 利润总额 ttm + 利息支出(财务费用) ttm - 利息收入(财务费用) ttm                                    | profit_before_tax_ttm_0 + financing_interest_expense_ttm_0 - financing_interest_income_ttm_0       |
| return_on_equity_ttm | 净资产收益率 ttm | 归属母公司净利润 ttm \* 2 / (归属母公司股东权益合计 ttm + 上期报表披露归属母公司股东权益合计 ttm) | net_profit_parent_company_ttm_0 \* 2 / (equity_parent_company_ttm_0 + equity_parent_company_ttm_1) |
| return_on_asset_ttm  | 总资产报酬率 ttm | 息税前利润 ttm / 总资产 ttm                                                                       | ebit_ttm / total_assets_ttm_0                                                                      |
