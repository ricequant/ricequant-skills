# futures.get_trading_parameters

<a id="rqdata-API-futures-get_trading_parameters"></a>
<a id="rqdata-API-futures-get_trading_parameters-params"></a>
<a id="rqdata-API-futures-get_trading_parameters-return"></a>
<a id="rqdata-API-futures-get_trading_parameters-example"></a>

模块：期货。来源：`rqdatac/services/future.py` 中的 `get_trading_parameters`（第 1195 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [期货口径](../../futures-conventions.md)

```python
futures.get_trading_parameters(order_book_ids, start_date=None, end_date=None, fields=None, market='cn')
```

获取期货保证金、手续费等交易参数信息。

**注意事项：**
- start_date 和 end_date 需同时传入或同时不传入。当不传入 start_date , end_date 参数时，查询时间在交易日 T 日 6.30 pm 之前，返回 T 日的数据；查询时点在 6.30pm 之后，返回交易日 T+1 日的数据。
- 保证金、手续费数据提供范围为 2010.04 月至今；限仓数据各交易所提供范围：
  中金所：2010-04-16 至今
  上期所：2013-10-08 至今
  大商所：2018-12-21 至今
  郑商所：2021-04-12 至今
  上能源：2021-06-11 至今
  广期所：2022-12-23 至今

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，若不指定日期，则默认为当前交易日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期 ，若不指定日期，则默认为当前交易日期

**`fields`** — `str | list[str], optional`

查询字段，可选字段见下方返回，默认返回所有字段

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场

## 返回

pandas.DataFrame
multi-index DataFrame，索引为 (order_book_id, trading_date)。包含以下字段：

- long_margin_ratio : float - 多头保证金率

- short_margin_ratio : float - 空头保证金率

- commission_type : str - 手续费类型（按成交量/按成交额）

- open_commission : float - 开仓手续费

- close_commission : float - 平仓手续费

- discount_rate : float - 平今折扣率

- close_commission_today : float - 平今仓手续费/率

- non_member_limit_rate : float - 非期货会员持仓限额比例

- client_limit_rate : float - 客户持仓限额比例

- non_member_limit : float - 非期货会员持仓限额(手)

- client_limit : float - 客户持仓限额(手)

- min_order_quantity : float - 最小开仓下单量(手)

- max_order_quantity : float - 最大开仓下单量(手)

- min_margin_ratio : float - 最低交易保证金

- daily_price_limit : float - 每日涨跌停板幅度

- trade_unit : float, 交易单位

- price_unit : float, 报价单位

## 示例

获取 ZN2705 20260521 的交易参数信息

```pycon
>>> futures.get_trading_parameters('ZN2705', 20260521, 20260521)
                            long_margin_ratio  short_margin_ratio commission_type  open_commission  close_commission  discount_rate  ...  non_member_limit  client_limit  min_margin_ratio  trade_unit  price_unit  daily_price_limit
order_book_id trading_date                                                                                                           ...
ZN2705        2026-05-21                 0.09                0.09       by_volume              3.0               3.0            0.0  ...            6000.0        6000.0              0.05        5吨/手    元(人民币)/吨               0.07
```
