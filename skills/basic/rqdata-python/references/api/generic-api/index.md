# 通用行情、资产与交易日历

[全部 API](../../api-index.md)

| API | 用途 |
| --- | --- |
| [all_instruments](all_instruments.md) | 获取某个国家市场的所有合约信息。 |
| [instruments](instruments.md) | 获取某个国家市场内一个或多个合约最新的详细信息。 |
| [id_convert](id_convert.md) | 将交易所和其他平台的股票代码转换成米筐的标准合约代码，目前仅支持 A 股、期货和期权代码转换。 |
| [get_price](get_price.md) | 获取指定合约或合约列表的行情数据（包含起止日期，周线、日线、分钟线和tick）。 |
| [get_auction_info](get_auction_info.md) | 获取科创板、创业板等股票合约盘后固定价格交易信息，可获取历史和实时 |
| [get_ticks](get_ticks.md) | 获取当日给定合约的 level1 快照行情，无法获取历史，获取历史请使用 get_price |
| [get_live_ticks](get_live_ticks.md) | 获取当前交易日的股票、期货、期权、ETF、常见指数和上金所现货等合约的 level1 快照行情，无法获取历史。 |
| [get_open_auction_info](get_open_auction_info.md) | 获取盘前集合竞价结束，交易所撮合后的 level 1 快照 |
| [current_minute](current_minute.md) | 获取给定合约当日最新的1分钟 k 线 |
| [get_price_change_rate](get_price_change_rate.md) | 获取指定标的的历史涨跌幅（基于后复权价格计算） |
| [current_snapshot](current_snapshot.md) | 获取某一合约当前的 LEVEL1 行情快照，支持集合竞价数据获取。 |
| [get_trading_dates](get_trading_dates.md) | 获取某个国家市场的交易日列表（起止日期加入判断）。 |
| [get_previous_trading_date](get_previous_trading_date.md) | 返回指定日期之前的第 n 个交易日 |
| [get_next_trading_date](get_next_trading_date.md) | 返回指定日期之后的第 n 个交易日 |
| [get_latest_trading_date](get_latest_trading_date.md) | 获取最近一个交易日（若当天为交易日，则返回当天；若当天为节假日，则返回上一个交易日） |
| [get_trading_hours](get_trading_hours.md) | 默认获取当前点国内市场合约字符串形式的连续竞价交易时间段。 |
| [get_trading_periods](get_trading_periods.md) | 默认获取当前点国内市场合约字符串形式的连续竞价交易时间段。 |
| [get_yield_curve](get_yield_curve.md) | 获取某个国家市场在一段时间内收益率曲线水平（包含起止日期）。 |
| [get_future_latest_trading_date](get_future_latest_trading_date.md) | 获取当天的最近一个期货交易日（从夜盘的集合竞价开始算起，作为新的交易日；若当天为节假日，则返回下一个交易日） |
| [get_vwap](get_vwap.md) | 获取日度成交量加权平均价格 |
| [is_data_ready](is_data_ready.md) | 获取数据更新状态 |
| [get_symbol_change_info](get_symbol_change_info.md) | 获取合约简称变更信息。 |
