# convertible.all_instruments

<a id="rqdata-API-convertible-all_instruments"></a>
<a id="rqdata-API-convertible-all_instruments-params"></a>
<a id="rqdata-API-convertible-all_instruments-return"></a>
<a id="rqdata-API-convertible-all_instruments-example-params"></a>

模块：可转债。来源：`rqdatac/services/convertible.py` 中的 `all_instruments`（第 165 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
convertible.all_instruments(date=None, market='cn')
```

获取所有可转债基础信息,传入日期可筛选该日上市状态合约列表

## 参数

**`date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

指定日期，筛选指定日期可交易的合约

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pd.DataFrame
包含以下字段的DataFrame：

- order_book_id : str - 可转债合约代码

- full_name : str - 债券全称

- symbol : str - 债券简称

- call_protection : int - 强赎保护期（月计），即此段时间不可强制赎回

- issue_price : float - 发行价格

- total_issue_size : float - 发行总规模

- listed_date : pd.Timestamp - 上市日

- de_listed_date : datetime - 债券摘牌日

- stop_trading_date : datetime - 停止交易日

- value_date : pd.Timestamp - 起息日

- maturity_date : pd.Timestamp - 到期日(初期公告披露的日期)

- early_maturity_date : pd.Timestamp - 实际到期日

- par_value : float - 面值

- coupon_rate : float - 发行票面利率

- coupon_frequency : float - 付息频率

- compensation_rate : float - 到期补偿利率

- conversion_start_date : pd.Timestamp - 转换期起始日

- conversion_end_date : pd.Timestamp - 转换期截止日

- redemption_price : float - 到期赎回价格

- stock_code : str - 对应股票的 order_book_id

- exchange : str - 交易所

- coupon_method : str - 债券计息方式

- trade_type : str - 交易方式

- bond_type : str - 债券分类(eb 可交换债券/cb 可转换债券/separately_traded 可分离债)

- issue_method : str - 发行方式

- list_announcement_date : pd.Timestamp - 上市公告书发布日

- pref_allocation_registration_date : pd.Timestamp - 老股东优先配售股权登记日

- pref_allocation_payment_end_date : pd.Timestamp - 老股东优先配售缴款日

## 示例

获取所有可转债基础信息：

```pycon
>>> convertible.all_instruments()
  order_book_id  symbol  full_name  exchange  bond_type  trade_type  value_date  maturity_date  par_value  coupon_rate  ...  coupon_method    total_issue_size
0  100001.XSHG  南化转债  南宁化工股份有限公司可转换公司债券  XSHG  convertible  clean_price  1998-08-03  2003-08-03  100.0  1.00  ...  stepup_rate    1.500000e+08
1  100009.XSHG  机场转债  上海国际机场股份有限公司可转换公司债券  XSHG  convertible  clean_price  2000-02-25  2005-02-25  100.0  0.80  ...  fixed_rate    1.350000e+09
2  100016.XSHG  民生转债  中国民生银行股份有限公司可转换公司债券  XSHG  convertible  clean_price  2003-02-27  2008-02-27  100.0  1.50  ...  fixed_rate    4.000000e+09
...
```
