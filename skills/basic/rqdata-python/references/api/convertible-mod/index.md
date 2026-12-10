# 可转债

[全部 API](../../api-index.md)

| API | 用途 |
| --- | --- |
| [convertible.all_instruments](convertible.all_instruments.md) | 获取所有可转债基础信息,传入日期可筛选该日上市状态合约列表 |
| [convertible.instruments](convertible.instruments.md) | 获取可转债合约基础信息。 |
| [convertible.get_conversion_price](convertible.get_conversion_price.md) | 获取可转债合约一段时期的转股价变动。信息来源为交易所的可转债转股统计公告 |
| [convertible.get_conversion_info](convertible.get_conversion_info.md) | 获取可转债合约一段时期的转股规模变动 |
| [convertible.get_call_info](convertible.get_call_info.md) | 获取可转债合约一段时期的强制赎回信息 |
| [convertible.get_put_info](convertible.get_put_info.md) | 获取可转债合约一段时期的持有人回售信息 |
| [convertible.get_cash_flow](convertible.get_cash_flow.md) | 获取可转债合约的现金流数据 |
| [convertible.is_suspended](convertible.is_suspended.md) | 判断某只可转债或列表在一段时间内是否全天停牌。若在查询期间内转债尚未上市，或已退市，函数则报错提示；若开始日期早于转债上市日期，则以转债上市日期作为开始日期 |
| [convertible.get_instrument_industry](convertible.get_instrument_industry.md) | 获取某个日期转债所属的行业分类，**转债行业分类即为对应正股上市公司行业分类** |
| [convertible.get_industry](convertible.get_industry.md) | 通过传入行业名称、行业指数代码或者行业代号，拿到指定行业的转债列表 |
| [convertible.get_accrued_interest_eod](convertible.get_accrued_interest_eod.md) | 获取可转债应计利息数据，应计利息从转债起息日起算 |
| [convertible.get_call_announcement](convertible.get_call_announcement.md) | 查询可转债赎回提示性公告数据，包含赎回和不赎回的信息 |
| [convertible.get_close_price](convertible.get_close_price.md) | 查询可转债当日收盘价的全价和净价数据 |
| [convertible.get_allotment_info](convertible.get_allotment_info.md) | 获取配债代码数据 |
| [convertible.get_indicators](convertible.get_indicators.md) | 获取可转债衍生指标 |
| [convertible.get_credit_rating](convertible.get_credit_rating.md) | 查询可转债债项评级数据 |
| [convertible.get_std_discount](convertible.get_std_discount.md) | 查询可转债标准劵折算率 |
| [convertible.rating](convertible.rating.md) | 按评级条件筛选可转债或发行主体。 |
| [convertible.get_latest_rating](convertible.get_latest_rating.md) | 获取指定日期及之前，各债券在各评级机构的最新评级记录。 |
