# 一致预期字段目录

[字段资料入口](index.md)

按接口区分指标字段和枚举值；固定返回结构、查询条件及示例见对应 API。

## consensus.get_comp_indicators

[API 调用说明](../api/alternative-data/consensus.get_comp_indicators.md) · [官方来源](https://www.ricequant.com/doc/sources/rqdata/python/alternative-data.md)

##### 表 1. 个股一致预期字段说明 {#rqdata-API-jrtz-fields-1}

| 字段名                                      | 字段说明                                     |
|-----|-----|
| comp_operating_revenue_t                    | 营业收入（T 年）                             |
| comp_con_operating_revenue_t1               | 一致预期营业收入（T+1 年）                   |
| comp_con_operating_revenue_t2               | 一致预期营业收入（T+2 年）                   |
| comp_con_operating_revenue_t3               | 一致预期营业收入（T+3 年）                   |
| comp_con_operating_revenue_ftm              | 一致预期营业收入（未来 12 个月）             |
| comp_net_profit_t                           | 净利润（T 年）                               |
| comp_con_net_profit_t1                      | 一致预期净利润（T+1 年）                     |
| comp_con_net_profit_t2                      | 一致预期净利润（T+2 年）                     |
| comp_con_net_profit_t3                      | 一致预期净利润（T+3 年）                     |
| comp_con_net_profit_ftm                     | 一致预期净利润（未来 12 个月）               |
| comp_eps_t                                  | 每股收益（T 年）                             |
| comp_con_eps_t1                             | 一致预期每股收益（T+1 年）                   |
| comp_con_eps_t2                             | 一致预期每股收益（T+2 年）                   |
| comp_con_eps_t3                             | 一致预期每股收益（T+3 年）                   |
| comp_con_eps_ftm                            | 一致预期每股收益（未来 12 个月）             |
| comp_net_asset_t                            | 净资产（T 年）                               |
| comp_con_net_asset_t1                       | 一致预期净资产（T+1 年）                     |
| comp_con_net_asset_t2                       | 一致预期净资产（T+2 年）                     |
| comp_con_net_asset_t3                       | 一致预期净资产（T+3 年）                     |
| comp_con_net_asset_ftm                      | 一致预期净资产（未来 12 个月）               |
| comp_cash_flow_t                            | 经营性活动现金净流量（T 年）                 |
| comp_con_cash_flow_t1                       | 一致预期经营性活动现金净流量（T+1 年）       |
| comp_con_cash_flow_t2                       | 一致预期经营性活动现金净流量（T+2 年）       |
| comp_con_cash_flow_t3                       | 一致预期经营性活动现金净流量（T+3 年）       |
| comp_con_cash_flow_ftm                      | 一致预期经营性活动现金净流量（未来 12 个月） |
| comp_roe_t                                  | 净资产收益率（T 年）                         |
| comp_con_roe_t1                             | 一致预期净资产收益率（T+1 年）               |
| comp_con_roe_t2                             | 一致预期净资产收益率（T+2 年）               |
| comp_con_roe_t3                             | 一致预期净资产收益率（T+3 年）               |
| comp_con_roe_ftm                            | 一致预期净资产收益率（未来 12 个月）         |
| comp_pe_t                                   | 市盈率（T 年）                               |
| comp_con_pe_t1                              | 一致预期市盈率（T+1 年）                     |
| comp_con_pe_t2                              | 一致预期市盈率（T+2 年）                     |
| comp_con_pe_t3                              | 一致预期市盈率（T+3 年）                     |
| comp_con_pe_ftm                             | 一致预期市盈率（未来 12 个月）               |
| comp_ps_t                                   | 市销率（T 年）                               |
| comp_con_ps_t1                              | 一致预期市销率（T+1 年）                     |
| comp_con_ps_t2                              | 一致预期市销率（T+2 年）                     |
| comp_con_ps_t3                              | 一致预期市销率（T+3 年）                     |
| comp_con_ps_ftm                             | 一致预期市销率（未来 12 个月）               |
| comp_pb_t                                   | 市净率（T 年）                               |
| comp_con_pb_t1                              | 一致预期市净率（T+1 年）                     |
| comp_con_pb_t2                              | 一致预期市净率（T+2 年）                     |
| comp_con_pb_t3                              | 一致预期市净率（T+3 年）                     |
| comp_con_pb_ftm                             | 一致预期市净率（未来 12 个月）               |
| comp_peg                                    | 一致预期 PEG                                 |
| comp_operating_revenue_growth_ratio_t       | 营业收入同比增长率（T 年）                   |
| comp_con_operating_revenue_growth_ratio_t1  | 一致预期营业收入同比增长率（T+1 年）         |
| comp_con_operating_revenue_growth_ratio_t2  | 一致预期营业收入同比增长率（T+2 年）         |
| comp_con_operating_revenue_growth_ratio_t3  | 一致预期营业收入同比增长率（T+3 年）         |
| comp_con_operating_revenue_growth_ratio_ftm | 一致预期营业收入同比增长率（未来 12 个月）   |
| comp_net_profit_growth_ratio_t              | 净利润同比增长率（T 年）                     |
| comp_con_net_profit_growth_ratio_t1         | 一致预期净利润同比增长率（T+1 年）           |
| comp_con_net_profit_growth_ratio_t2         | 一致预期净利润同比增长率（T+2 年）           |
| comp_con_net_profit_growth_ratio_t3         | 一致预期净利润同比增长率（T+3 年）           |
| comp_con_net_profit_growth_ratio_ftm        | 一致预期净利润同比增长率（未来 12 个月）     |
| con_grd_coef                                | 一致预期评级系数(6 个月)                     |
| con_targ_price                              | 一致预期目标价(6 个月)                       |
| ty_profit_t1                                | 天眼预期净利润（T+1 年）                     |
| ty_profit_t2                                | 天眼预期净利润（T+2 年）                     |
| ty_profit_t3                                | 天眼预期净利润（T+3 年）                     |
| ty_profit_ftm                               | 天眼预期净利润（未来 12 个月）               |
| ty_eps_t1                                   | 天眼预期每股收益（T+1 年）                   |
| ty_eps_t2                                   | 天眼预期每股收益（T+2 年）                   |
| ty_eps_t3                                   | 天眼预期每股收益（T+3 年）                   |
| ty_eps_ftm                                  | 天眼预期每股收益（未来 12 个月）             |


##### 表 1.1 个股一致预期字段说明 {#rqdata-API-jrtz-fields-1-1}

| 字段名                        | 字段说明                                                    |
|-----|-----|
| comp_con_operating_revenue_t1 | 一致预期营业收入（T+1 年）                                  |
| comp_con_operating_revenue_t2 | 一致预期营业收入（T+2 年）                                  |
| comp_con_operating_revenue_t3 | 一致预期营业收入（T+3 年）                                  |
| comp_con_net_profit_t1        | 一致预期净利润（T+1 年）                                    |
| comp_con_net_profit_t2        | 一致预期净利润（T+2 年）                                    |
| comp_con_net_profit_t3        | 一致预期净利润（T+3 年）                                    |
| comp_con_eps_t1               | 一致预期每股收益（T+1 年）                                  |
| comp_con_eps_t2               | 一致预期每股收益（T+2 年）                                  |
| comp_con_eps_t3               | 一致预期每股收益（T+3 年）                                  |
| comp_con_eps_ftm              | 一致预期每股收益（未来 12 个月）                            |
| comp_con_cash_flow_t1         | 一致预期经营性活动现金净流量（T+1 年）                      |
| comp_con_cash_flow_t2         | 一致预期经营性活动现金净流量（T+2 年）                      |
| comp_con_cash_flow_t3         | 一致预期经营性活动现金净流量（T+3 年）                      |
| con_targ_price                | 一致预期目标价(6 个月)<br/>仅在 report_range=0、1、3 时返回 |



## consensus.get_indicator

[API 调用说明](../api/alternative-data/consensus.get_indicator.md) · [官方来源](https://www.ricequant.com/doc/sources/rqdata/python/alternative-data.md)

#### 表 2. 个股盈利预测综合指标说明 {#rqdata-API-jrtz-get_indicator-fields-2}

| 字段名                            | 字段说明                                       |
|-----|-----|
| report_title                      | 报告标题                                       |
| data_source                       | 数据来源<br/>0-公司报告数据<br/>1-行业报告数据 |
| author                            | 作者姓名                                       |
| summary                           | 摘要                                           |
| net_profit_t                      | 预测净利润(T 年)                               |
| net_profit_t1                     | 预测净利润(T+1 年)                             |
| net_profit_t2                     | 预测净利润(T+2 年)                             |
| revenue_t                         | 预测营业收入(T 年)                             |
| revenue_t1                        | 预测营业收入(T+1 年)                           |
| revenue_t2                        | 预测营业收入(T+2 年)                           |
| net_asset_t                       | 预测净资产(T 年)                               |
| net_asset_t1                      | 预测净资产(T+1 年)                             |
| net_asset_t2                      | 预测净资产(T+2 年)                             |
| cash_from_operating_activities_t  | 预测经营性活动现金净流量(T 年)                 |
| cash_from_operating_activities_t1 | 预测经营性活动现金净流量(T+1 年)               |
| cash_from_operating_activities_t2 | 预测经营性活动现金净流量(T+2 年)               |
| profit_from_operation_t           | 预测营业利润(T 年)                             |
| profit_from_operation_t1          | 预测营业利润(T+1 年)                           |
| profit_from_operation_t2          | 预测营业利润(T+2 年)                           |
| cost_of_goods_sold_t              | 预测营业成本(T 年)                             |
| cost_of_goods_sold_t1             | 预测营业成本(T+1 年)                           |
| cost_of_goods_sold_t2             | 预测营业成本(T+2 年)                           |
| profit_before_tax_t               | 预测税前利润(T 年)                             |
| profit_before_tax_t1              | 预测税前利润(T+1 年)                           |
| profit_before_tax_t2              | 预测税前利润(T+2 年)                           |
| ebit_t                            | 预测息税前利润(EBIT)(T 年)                     |
| ebit_t1                           | 预测息税前利润(EBIT)(T+1 年)                   |
| ebit_t2                           | 预测息税前利润(EBIT)(T+2 年)                   |
| operating_revenue_per_share_t     | 预测每股营业收入(T 年)                         |
| operating_revenue_per_share_t1    | 预测每股营业收入(T+1 年)                       |
| operating_revenue_per_share_t2    | 预测每股营业收入(T+2 年)                       |
| eps_t                             | 预测每股收益(T 年)                             |
| eps_t1                            | 预测每股收益(T+1 年)                           |
| eps_t2                            | 预测每股收益(T+2 年)                           |
| bps_t                             | 预测每股净资产(T 年)                           |
| bps_t1                            | 预测每股净资产(T+1 年)                         |
| bps_t2                            | 预测每股净资产(T+2 年)                         |
| share_cap_chg_date                | 摊薄股本变动日                                 |
| report_main_id                    | 报告主要股票代码或行业代码                     |
| grade_coef                        | 评级系数                                       |
| targ_price                        | 目标价位                                       |
| ebitda_t                          | 预测税息折旧及摊销前利润(EBITDA)(T 年)         |
| ebitda_t1                         | 预测税息折旧及摊销前利润(EBITDA)(T+1 年)       |
| ebitda_t2                         | 预测税息折旧及摊销前利润(EBITDA)(T+2 年)       |
| profit_res_t                      | 预测净利润（备考）(T 年)                       |
| profit_res_t1                     | 预测净利润（备考）(T+1 年)                     |
| profit_res_t2                     | 预测净利润（备考）(T+2 年)                     |
| operate_cash_flow_per_share_t     | 预测每股经营性活动现金净流量(T 年)             |
| operate_cash_flow_per_share_t1    | 预测每股经营性活动现金净流量(T+1 年)           |
| operate_cash_flow_per_share_t2    | 预测每股经营性活动现金净流量(T+2 年)           |
| profit_chg_t                      | 盈利预测变动(T 年)                             |
| profit_chg_t1                     | 盈利预测变动(T+1 年)                           |
| profit_chg_t2                     | 盈利预测变动(T+2 年)                           |
| grade_chg_t                       | 投资评级变动(T 年)                             |
| grade_chg_t1                      | 投资评级变动(T+1 年)                           |
| grade_chg_t2                      | 投资评级变动(T+2 年)                           |
| targ_price_chg_t                  | 目标价变动(T 年)                               |
| targ_price_chg_t1                 | 目标价变动(T+1 年)                             |
| targ_price_chg_t2                 | 目标价变动(T+2 年)                             |
| chg_reason_t                      | 变动原因(T 年)                                 |
| chg_reason_t1                     | 变动原因(T+1 年)                               |
| chg_reason_t2                     | 变动原因(T+2 年)                               |



## consensus.get_price

[API 调用说明](../api/alternative-data/consensus.get_price.md) · [官方来源](https://www.ricequant.com/doc/sources/rqdata/python/alternative-data.md)

##### 表 3. 个股一致预期股价预测字段说明 {#rqdata-API-jrtz-fields-3}

| 字段名                   | 字段说明                                                                  |
|-----|-----|
| half_year_target_price   | 预测价格(T+0.5 年)                                                        |
| one_year_target_price    | 预测价格(T+1 年)                                                          |
| quarter_recommendation   | 评级系数(T+0.25 年)                                                       |
| half_year_recommendation | 评级系数（T+0.5 年）                                                      |
| one_year_recommendation  | 评级系数 （ T+1 年）                                                      |
| price_raw                | 目标价位（原始值）                                                        |
| price_prd                | 价位时段 M06 6 个月,Y01 1 年                                              |
| grd_coef                 | 评级系数 强力买入 1.00、 买入 2.00 、 观望 3.00、适度减持 4.00、卖出 5.00 |
| grd_prd                  | 评级时段 1 短期(3 个月)；2 中期(6 个月)；3 长期(12 个月)                  |



## consensus.get_expect_prob

[API 调用说明](../api/alternative-data/consensus.get_expect_prob.md) · [官方来源](https://www.ricequant.com/doc/sources/rqdata/python/alternative-data.md)

##### 表 4. 预期类别代码说明 {#rqdata-API-jrtz-fields-4}

<br/>

###### 超预期

| info_classification | 字段说明                                                      |
|-----|-----|
| 1101                | 分析师上调（剔除明星分析师）                                  |
| 1102                | 明星分析师上调                                                |
| 1103                | 业绩公告后分析师全部上调                                      |
| 1201                | 业绩公告后一致预期净利润大幅上调                              |
| 1301                | 研报标题超预期                                                |
| 1302                | 研报摘要超预期                                                |
| 1401                | 业绩预告/快报超上次预期                                       |
| 1403                | 业绩预告/快报超一致预期                                       |
| 1405                | 本期财报净利润超一致预期净利润（单季度）                      |
| 1501                | 本期财报净利润同比增速超年度一致预期净利润同比增速            |
| 1502                | 本次预告/快报净利润同比增速超年度一致预期净利润同比增速       |
| 1503                | 本期财报净利润同比增速超一致预期净利润同比增速（单季度）      |
| 1504                | 本次预告/快报净利润同比增速超一致预期净利润同比增速（单季度） |

###### 低于预期

| info_classification | 字段说明                                                        |
|-----|-----|
| 2101                | 分析师下调                                                      |
| 2102                | 明星分析师下调（名字待定）                                      |
| 2103                | 业绩公告后分析师全部下调                                        |
| 2201                | 研报标题低于预期                                                |
| 2302                | 研报摘要低于预期                                                |
| 2401                | 业绩预告/快报低于上次预期                                       |
| 2403                | 业绩预告/快报低于一致预期                                       |
| 2405                | 本期财报净利润低于一致预期净利润（单季度）                      |
| 2501                | 本期财报净利润同比增速低于年度一致预期净利润同比增速            |
| 2502                | 本次预告/快报净利润同比增速低于年度一致预期净利润同比增速       |
| 2503                | 本期财报净利润同比增速低于一致预期净利润同比增速（单季度）      |
| 2504                | 本次预告/快报净利润同比增速低于一致预期净利润同比增速（单季度） |



## consensus.get_analyst_momentum

[API 调用说明](../api/alternative-data/consensus.get_analyst_momentum.md) · [官方来源](https://www.ricequant.com/doc/sources/rqdata/python/alternative-data.md)

##### 分析师动能指标 {#consensus-analyst-momentum-fields}

| 参数                  | 类型       | 说明                                 |
|-----|-----|-----|
| profit_chg_1w         | _float_    | 净利润 1 周变化率                    |
| profit_chg_1w_rank    | _int_      | 净利润 1 周变化率排名                |
| profit_chg_1w_sco     | _float_    | 净利润 1 周变化率得分                |
| profit_chg_2w         | _float_    | 净利润 2 周变化率                    |
| profit_chg_2w_rank    | _int_      | 净利润 2 周变化率排名                |
| profit_chg_2w_sco     | _float_    | 净利润 2 周变化率得分                |
| profit_chg_1m         | _float_    | 净利润 1 月变化率                    |
| profit_chg_1m_rank    | _int_      | 净利润 1 月变化率排名                |
| profit_chg_1m_sco     | _float_    | 净利润 1 月变化率得分                |
| profit_chg_2m         | _float_    | 净利润 2 月变化率                    |
| profit_chg_2m_rank    | _int_      | 净利润 2 月变化率排名                |
| profit_chg_2m_sco     | _float_    | 净利润 2 月变化率得分                |
| profit_chg_3m         | _float_    | 净利润 3 月变化率                    |
| profit_chg_3m_rank    | _int_      | 净利润 3 月变化率排名                |
| profit_chg_3m_sco     | _float_    | 净利润 3 月变化率得分                |
| op_reven_chg_1w       | _float_    | 业务收入 1 周变化率                  |
| op_reven_chg_1w_rank  | _int_      | 业务收入 1 周变化率排名              |
| op_reven_chg_1w_sco   | _float_    | 业务收入 1 周变化率得分              |
| op_reven_chg_2w       | _float_    | 业务收入 2 周变化率                  |
| op_reven_chg_2w_rank  | _int_      | 业务收入 2 周变化率排名              |
| op_reven_chg_2w_sco   | _float_    | 业务收入 2 周变化率得分              |
| op_reven_chg_1m       | _float_    | 业务收入 1 月变化率                  |
| op_reven_chg_1m_rank  | _int_      | 业务收入 1 月变化率排名              |
| op_reven_chg_1m_sco   | _float_    | 业务收入 1 月变化率得分              |
| op_reven_chg_2m       | _float_    | 业务收入 2 月变化率                  |
| op_reven_chg_2m_rank  | _int_      | 业务收入 2 月变化率排名              |
| op_reven_chg_2m_sco   | _float_    | 业务收入 2 月变化率得分              |
| op_reven_chg_3m       | _float_    | 业务收入 3 月变化率                  |
| op_reven_chg_3m_rank  | _int_      | 业务收入 3 月变化率排名              |
| op_reven_chg_3m_sco   | _float_    | 业务收入 3 月变化率得分              |
| ty_est_dev            | _float_    | 天眼预期偏离度                       |
| ty_est_dev_rank       | _int_      | 天眼预期偏离度排名                   |
| ty_est_dev_sco        | _float_    | 天眼预期偏离度得分                   |
| est_em_bic_sco        | _float_    | 预期动能得分(考虑业务收入变化率)     |
| est_em_non_bic_sco    | _float_    | 预期动能得分(不考虑业务收入变化率)   |
| grd_em_1m             | _float_    | 评级动能 1 月                        |
| grd_em_1m_rank        | _int_      | 评级动能 1 月排名                    |
| grd_em_1m_sco         | _float_    | 评级动能 1 月得分                    |
| grd_em_2m             | _float_    | 评级动能 2 月                        |
| grd_em_2m_rank        | _int_      | 评级动能 2 月排名                    |
| grd_em_2m_sco         | _float_    | 评级动能 2 月得分                    |
| grd_em_3m             | _float_    | 评级动能 3 月                        |
| grd_em_3m_rank        | _int_      | 评级动能 3 月排名                    |
| grd_em_3m_sco         | _float_    | 评级动能 3 月得分                    |
| targ_price_space      | _float_    | 目标价涨升空间                       |
| targ_price_space_rank | _int_      | 目标价涨升空间排名                   |
| targ_price_space_sco  | _float_    | 目标价涨升空间得分                   |
| grd_em_sco            | _float_    | 评级动能得分                         |
| ana_em_bic_sco        | _float_    | 分析师动能得分(考虑业务收入变化率)   |
| ana_em_non_bic_sco    | _float_    | 分析师动能得分(不考虑业务收入变化率) |
