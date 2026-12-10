# is_data_ready

<a id="rqdata-API-is_data_ready"></a>
<a id="rqdata-API-is_data_ready-params"></a>
<a id="rqdata-API-is_data_ready-type"></a>
<a id="rqdata-API-is_data_ready-return"></a>
<a id="rqdata-API-is_data_ready-example"></a>

模块：通用行情、资产与交易日历。来源：`rqdatac/services/basic.py` 中的 `is_data_ready`（第 2838 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
is_data_ready(categories=None, expected_date=None, market=None)
```

获取数据更新状态

## 参数

**`categories`** — `str | list[str]`

数据种类，如 stock_daybar, stock_minbar；不传入时返回所有数据状态

- stock_daybar : 股票日线

- stock_minbar : 股票分钟线

- stock_tick : 股票 tick

- exchange_index_daybar : 交易所指数日线

- exchange_index_minbar : 交易所指数分钟线

- exchange_index_tick : 交易所指数 tick

- etf_daybar : ETF日线

- etf_minbar : ETF分钟线

- etf_tick : ETF tick

- lof_daybar : LOF日线

- lof_minbar : LOF分钟线

- lof_tick : LOF tick

- future_daybar : 期货日线

- future_minbar : 期货分钟线

- future_tick : 期货 tick

- option_daybar : 期权日线

- option_minbar : 期权分钟线

- option_tick : 期权 tick

- convertible_daybar : 可转债日线

- convertible_minbar : 可转债分钟线

- convertible_tick : 可转债 tick

- spot_daybar : 现货日线

- spot_minbar : 现货分钟线

- spot_tick : 现货 tick

- repo_daybar : 回购日线

- repo_minbar : 回购分钟线

- repo_tick : 回购 tick

- reits_daybar : REITs日线

- reits_minbar : REITs分钟线

- reits_tick : REITs tick


**`expected_date`** — `date like`

期望数据日期

**`market`** — `str | list[str]`

市场，支持 cn/hk

## 返回

pandas.DataFrame
包含以下字段：

- market: str, 市场

- category: str, 数据种类

- ready: bool, 是否已更新完毕

- latest_date: pd.Timestamp, 数据最新日期

- expect_date: pd.Timestamp, 期望数据最新日期

- update_time : pandas.Timestamp, 最近一次更新成功时间

## 示例

```pycon
>>> rqdatac.is_data_ready()
                                        ready latest_date expected_date
    market  category
    cn      stock_daybar                 True 2026-05-20    2026-05-20
            stock_minbar                 True 2026-05-20    2026-05-20
            future_daybar                True 2026-05-20    2026-05-20
            future_minbar                True 2026-05-20    2026-05-20
            etf_daybar                   True 2026-05-20    2026-05-20
            etf_minbar                   True 2026-05-20    2026-05-20
            lof_daybar                   True 2026-05-20    2026-05-20
            lof_minbar                   True 2026-05-20    2026-05-20
            convertible_daybar           True 2026-05-20    2026-05-20
            convertible_minbar          False 2026-05-19    2026-05-20
            option_daybar                True 2026-05-20    2026-05-20
            option_minbar               False 2026-05-19    2026-05-20
```
