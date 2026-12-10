# convertible.instruments

<a id="rqdata-API-convertible-instruments"></a>
<a id="rqdata-API-convertible-instruments-params"></a>
<a id="rqdata-API-convertible-instruments-return"></a>
<a id="rqdata-API-convertible-instruments-example-params"></a>

模块：可转债。来源：`rqdatac/services/convertible.py` 中的 `instruments`（第 274 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
convertible.instruments(order_book_ids, market='cn')
```

获取可转债合约基础信息。

## 参数

**`order_book_ids`** — `str | list[str]`

可转债合约代码

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

Instrument | list[Instrument]

可转债 / 可转债 Instrument 对象：

- order_book_id : str, 可转债合约代码

- full_name : str, 债券全称

- symbol : str, 债券简称

- call_protection : integer, 强赎保护期（月计），即此段时间不可强制赎回

- issue_price : float, 发行价格

- total_issue_size : float, 发行总规模

- listed_date : pandas.Timestamp, 上市日

- de_listed_date : pandas.Timestamp, 债券摘牌日

- stop_trading_date : pandas.Timestamp, 停止交易日

- value_date : pandas.Timestamp, 起息日

- maturity_date : pandas.Timestamp, 到期日(初期公告披露的日期)

- early_maturity_date : pandas.Timestamp, 实际到期日

- par_value : float, 面值

- coupon_rate : float, 发行票面利率

- coupon_frequency : float, 付息频率

- compensation_rate : float, 到期补偿利率

- conversion_start_date : pandas.Timestamp, 转换期起始日

- conversion_end_date : pandas.Timestamp, 转换期截止日

- redemption_price : float, 到期赎回价格

- stock_code : str, 对应股票的 order_book_id

- exchange : str, 交易所

- coupon_method : str, 债券计息方式

- trade_type : str, 交易方式

- bond_type : str, 债券分类; eb 可交换债券; cb 可转换债券; separately_traded 就是上交所和深交所公布的可分离债

- issue_method : str, 发行方式

- list_announcement_date : pandas.Timestamp, 上市公告书发布日

- pref_allocation_registration_date : pandas.Timestamp, 老股东优先配售股权登记日

- pref_allocation_payment_end_date : pandas.Timestamp, 老股东优先配售缴款日

## 示例

获取 110074.XSHG 的基础信息：

```pycon
>>> convertible.instruments("110074.XSHG")
```

Instrument(
order_book_id='110074.XSHG',
symbol='精达转债',
full_name='铜陵精达特种电磁线股份有限公司公开发行可转换公司债券',
exchange='XSHG',
bond_type='cb',
trade_type='dirty_price',
value_date=datetime.datetime(2020, 8, 19, 0, 0),
listed_date=datetime.datetime(2020, 9, 21, 0, 0),
maturity_date=datetime.datetime(2026, 8, 19, 0, 0),
early_maturity_date=None,
par_value=100.0,
coupon_rate=0.004,
coupon_frequency=1,
coupon_method='stepup_rate',
compensation_rate=0.1,
total_issue_size=787000000.0,
de_listed_date=datetime.datetime(2026, 8, 19, 0, 0),
stock_code='600577.XSHG',
conversion_start_date=datetime.datetime(2021, 2, 25, 0, 0),
conversion_end_date=datetime.datetime(2026, 8, 18, 0, 0),
redemption_price=112.0,
stop_trading_date=None,
issue_price=100.0,
issue_method='上网定价,老股东优先配售',
list_announcement_date=datetime.datetime(2020, 9, 17, 0, 0),
pref_allocation_registration_date=datetime.datetime(2020, 8, 18, 0, 0),
pref_allocation_payment_end_date=datetime.datetime(2020, 8, 19, 0, 0),
call_protection=6.0
)

获取 110030.XSHG 格力转债的票息率

```pycon
>>> convertible.instruments("110030.XSHG").coupon_rate_table()
```
