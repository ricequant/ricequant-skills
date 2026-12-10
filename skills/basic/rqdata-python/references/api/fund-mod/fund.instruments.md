# fund.instruments

<a id="rqdata-API-fund-instruments"></a>
<a id="rqdata-API-fund-instruments-params"></a>
<a id="rqdata-API-fund-instruments-return"></a>
<a id="rqdata-API-fund-instruments-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `instruments`（第 311 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.instruments(order_book_ids, market='cn')
```

获取基金基础信息

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码，例如 '000001'

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

Instrument object or list
包含以下字段：

- order_book_id : str, 合约代码

- transition_time : int, 合约代码复用次数，代码从来都属于唯一个基金，则 transition_time 为零

- symbol : str, 证券的名称

- issuer : str, 基金公司(即将被废弃，同字段请使用`amc`)

- fund_manager : str, 基金经理

- establishement_date : pandas.Timestamp, 基金成立日

- listed_date : pandas.Timestamp, 基金上市日

- stop_date : pandas.Timestamp, 基金终止日

- de_listed_date : pandas.Timestamp, 基金退市日

- benchmark : str, 业绩比较基准

- latest_size : float, 最新基金规模（单位：元）

- abbrev_symbol : str, 基金简称

- object : str, 投资目标

- investment_scope : str, 投资范围

- min_investment : str, 基金最小投资额

- type : str, 合约的资产类型

- fund_type : str, 基金类型

- least_redeem : str, 最小申赎份额，仅对 ETF 展示

- amc : str, 基金公司

- amc_id : str, 基金公司 ID

- accrued_daily : bool, 货币基金收益分配方式(份额结转方式) 按日结转还是其他结转

- exchange : str, 交易所，`XSHE` - 深交所, `XSHG` - 上交所

- round_lot : int, 一手对应多少份，通常公募基金一手是 1 份

- trustee : int, 基金托管人代码

- redeem_amount_days : int, 赎回款到账天数

- confirmation_days : int, 申赎份额确认天数

## 示例

查询某基金合约信息

```pycon
>>> fund.instruments('000014')
Instrument(order_book_id='000014', benchmark='100.0％×一年定期存款收益率(税后)加1.2%', issuer='华夏基金管理有 限公司', establishment_date='2013-03-19', listed_date='2013-03-19', de_listed_date='0000-00-00', stop_date='0000-00-00', symbol='华夏聚利债券', fund_manager='何家琪', fund_type='Bond', accrued_daily=False, latest_size=667046240.1, type='PublicFund', transition_time=1, exchange='', amc_id='41511', amc='华夏基金管理有限公司', abbrev_symbol='华夏聚利',..., min_investment=1.0, object='在控制风险的前提下，追求较高的当期收入和总回报。', trustee=3037, redeem_amount_days=7, confirmation_days=1, round_lot=1.0)
```

当某个旧基金的合约代码被重复使用，如何查找它的历史合约信息

```pycon
>>> fund.instruments('000014_CH0')
Instrument(order_book_id='000014_CH0', benchmark='100.0％×一年定期存款收益率(税后)加1.2%', issuer='华夏基金管理有限公司', establishment_date='2013-03-19', listed_date='2013-03-19', symbol='华夏一年债', accrued_daily=False, fund_type='Bond', transition_time=0, de_listed_date='2014-03-19', stop_date='2014-03-19', latest_size=4016611053.94, type='PublicFund', exchange='', amc_id='41511', amc='华夏基金管理有限公司', round_lot=1.0)
```
