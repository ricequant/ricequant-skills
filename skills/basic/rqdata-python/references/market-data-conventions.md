# 行情与市场数据口径

行情复权、统计聚合、停牌、基金及跨市场查询时按需读取。期权的调整和历史属性另见 [期权口径](options-conventions.md)，期货连续及夜盘另见 [期货口径](futures-conventions.md)。

bar/tick 的公共字段、类型、盘口格式与市场差异集中维护在 [Bar/Tick 行情字段](market-data-fields.md)，各行情 API 不重复展开字段表。

## 价格与量额

- 通用 [get_price](api/generic-api/get_price.md) 中，股票和 ETF 日/分钟行情可复权，Tick 为不复权；`pre`/`post` 与 `pre_volume`/`post_volume` 的区别在成交量调整方式，不是两种不同的价格复权方式。
- `prev_close` 是交易所披露的原始昨收价，不受通用行情复权参数影响。不要直接把复权 `close` 与原始 `prev_close` 混算涨跌幅。
- Tick 的 `volume`、`total_turnover` 是当天累计值，不逐条求和当作区间成交量/额。需要差分时处理交易日边界及数据异常；Bar 字段含义按对应接口确认。
- 金额、数量、比例、手数和币种按字段说明确认，不从字段名称或其他市场的惯例推断单位。

## 时间与数据形成

- 使用 RQData 交易日历区分自然日与交易日；分钟时间戳、交易时段及期货夜盘归属按返回字段和合约规则处理。
- 实时分钟线基于盘中已接收 Tick 聚合，延迟到达的数据可能未纳入。盘后历史分钟线会重新清洗聚合，不能假定两者始终完全相同；有差异时以盘后历史数据为准。
- 跨休市时段的分钟聚合不能仅按墙上时钟推断有效交易分钟数，具体切片方式查接口说明。

## 停牌与历史资产

- 通用 `get_price` 的 `skip_suspended=False` 会用停牌前数据补齐；补齐价格不等于当日发生真实成交。`True` 会跳过停牌期。
- 缺失值不等于零，空结果不自动意味着停牌。历史研究应核实上市/退市日期、代码变更以及当时资产池。

## 基金与扩展模块

- 在 Python 中使用基金专属 `fund.*` 接口需安装对应 rqdatac_fund 扩展；其他扩展要求以接口为准。CLI 通过 HTTP 请求数据，不需要在本地安装这些 Python 扩展。Python 缺包由既有环境管理流程处理。
- 基金专属代码格式与 ETF 通用行情代码不同，见 [SKILL.md](../SKILL.md#合约代码格式)。场外基金不具有场内交易的日/分钟/Tick 行情，净值与交易价格也不同。
- 新闻、ESG 等接口的扩展包要求、更新频率和数据起始时间保留在对应接口或在线来源中；不把覆盖范围写成永久规则。

## 市场特有差异

- 部分深市指数的成交量/额口径在米筐与交易所公布数据之间不同，不据差异直接判断数据错误。涉及特定指数时核实[指数数据约定](https://www.ricequant.com/doc/rqdata/python/indices-mod#rqdata-API-indices-agreement)。
- 港股部分财务接口做过币种转换，见 [财务口径](financial-conventions.md) 及对应接口，不对所有港股字段一概换汇。

[通用行情来源](https://www.ricequant.com/doc/rqdata/python/generic-api) · [基金来源](https://www.ricequant.com/doc/rqdata/python/fund-mod)。
