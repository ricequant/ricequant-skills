# Bar/Tick 行情字段

行情接口共用的字段定义。字段目录不代表每个接口都返回全部字段；查询范围、复权和频率限制以对应 API 为准。

日线、周线通常使用 `date` 索引；分钟线、tick 使用 `datetime` 索引。两者在 DataFrame 中通常为 `pandas.Timestamp`，不作为普通数据列重复列出。Tick 对象的 `datetime` 是时间戳属性。`trading_date` 是独立数据字段，夜盘场景需区分自然日期与交易日。

## 公共字段

- open : float, 开盘价；bar 为该区间开盘价，tick 为当日开盘价。
- high : float, 最高价；bar 为该区间最高价，tick 为当日最高价。
- low : float, 最低价；bar 为该区间最低价，tick 为当日最低价。
- total_turnover : float, 成交额；bar 为该区间成交额，tick 为当日累计成交额。
- volume : float, 成交量；bar 为该区间成交量，tick 为当日累计成交量。

## bar 独有字段

- close : float, 该区间收盘价。

## tick 独有字段

盘口字段用于具有对应盘口数据的资产；米筐指数 tick 不包含盘口。

- last : float, 最新价。
- change_rate : float, 涨跌幅。
- a1~a5 : float, 卖一至五档报盘价格；港股可查询至 a10。
- a1_v~a5_v : float, 卖一至五档报盘量；港股可查询至 a10_v。
- b1~b5 : float, 买一至五档报盘价格；港股可查询至 b10。
- b1_v~b5_v : float, 买一至五档报盘量；港股可查询至 b10_v。

## 部分市场、类型或频率共用字段

- prev_close : float, 昨日收盘价；用于日线和 tick。通用市场及港股 bar 中为交易所披露的原始昨收价，
  复权方法对该字段无效。
- limit_up : float, 涨停价；通用市场部分资产的日线及 tick、港股 bar 及 tick 适用。
- limit_down : float, 跌停价；适用范围同 limit_up。
- num_trades : int, 成交笔数；bar 为该区间成交笔数，tick 为当日累计成交笔数。
  通用市场股票、ETF、LOF、可转债数据的提供范围为 2021-06-25 至今；港股字段值为 NaN。
- trading_date : pandas.Timestamp | datetime.date | int, 归属交易日；历史行情通常为 pandas.Timestamp，
  get_ticks/get_live_ticks 转为 datetime.date，current_minute 保留服务端 YYYYMMDD 整数值。
  通用市场及港股 tick，以及期货等具有该字段的分钟线适用；期货夜盘的交易日可能与 datetime 的自然日期不同。

## 期货、期权等类型的字段

- open_interest : float, 累计持仓量；期货、期权及上金所现货的日线、分钟线、周线适用，期货 tick 也可用。
- settlement : float, 结算价；期货、期权及上金所现货日线、周线适用。
- prev_settlement : float, 昨日结算价；期货、期权及上金所现货日线、期货 tick 适用，期货和上金所现货周线也可用。
- day_session_open : float, 日盘开盘价；期货、期权日线、周线适用。
- dominant_id : str, 实际合约的 order_book_id；期货 888 系主力连续合约适用。
- strike_price : float, 行权价；期权日线、周线适用。
- contract_multiplier : float, 合约乘数；期权日线、周线适用。

## 场内基金字段

- iopv : float, 场内基金实时估算净值；场内基金的 bar 及 tick 适用。
- prev_iopv : float, 场内基金前估算净值；支持该字段的基金 tick、快照适用。

## 实时快照的表示差异

`current_snapshot` 返回 Tick 对象，其他查询通常返回 DataFrame。对象的盘口按列表表示：

| 属性 | 类型 | 含义 |
| --- | --- | --- |
| order_book_id | str | 合约代码 |
| asks / bids | list | 卖出 / 买入报盘价格，索引 0 对应第一档 |
| ask_vols / bid_vols | list | 卖出 / 买入报盘数量，索引 0 对应第一档 |
| trading_phase_code | str | 深交所股票交易状态：T 正常交易、H 临时停牌、P 全天停牌 |

快照的 `close`、`settlement` 是现货当日收盘价、当日结算价；`close` 约 15:30 可取，可用是否大于 0 判断是否已有值。
它们不等同于分钟 bar 的区间收盘价。其他价格、持仓量字段沿用上文对应含义。
`get_live_ticks` 的期货、期权结果还可能含 `update_time`（交易所更新时间）；具体表示以接口实际返回为准。

## 接口使用范围

| API | 使用的字段与特有行为 |
| --- | --- |
| [get_price](api/generic-api/get_price.md) | 按市场、资产类型和频率使用 bar/tick 字段；港股、米筐指数差异见下节 |
| [get_ticks](api/generic-api/get_ticks.md)、[get_live_ticks](api/generic-api/get_live_ticks.md) | 当日 tick，成交量/额为当日累计值，字段随股票、基金、期货或期权变化 |
| [current_minute](api/generic-api/current_minute.md) | 最新一分钟 bar；成交量/额为分钟区间值，成交额名为 total_turnover；类型相关字段还包括 num_trades、trading_date、open_interest、iopv |
| [current_snapshot](api/generic-api/current_snapshot.md) | Tick 对象，盘口用列表，交易状态及现货收盘/结算字段见上节 |
| [get_open_auction_info](api/generic-api/get_open_auction_info.md) | 盘前集合竞价结束后的撮合快照，不代表连续交易时段的 bar |
| [futures.get_dominant_price](api/futures-mod/futures.get_dominant_price.md) | 期货 bar/tick；dominant_id 为实际主力合约；复权时 total_turnover 置为 0 |
| [futures.get_exchange_daily](api/futures-mod/futures.get_exchange_daily.md) | 交易所日线：open、close、high、low、total_turnover、volume、settlement、prev_settlement、open_interest |

字段类型是语义类型，缺失值可能使整数列以浮点类型表示。数量、金额和币种以对应市场、合约与接口说明为准。

## 市场差异

米筐指数 bar 的字段为 open、close、high、low、total_turnover、volume、prev_close；
tick 的字段为 open、high、low、last、prev_close、total_turnover、volume、change_rate。
港股 bar 使用上述公共字段、close、prev_close、limit_up、limit_down、num_trades；
tick 还提供 last、change_rate、trading_date 及买卖一至十档盘口字段。
港股 limit_up、limit_down、num_trades 的字段值为 NaN。
