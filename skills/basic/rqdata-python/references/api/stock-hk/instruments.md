# instruments

<a id="rqdata-API-instruments_hk"></a>
<a id="rqdata-API-instruments-hk-params"></a>
<a id="rqdata-API-instruments-hk-return"></a>
<a id="rqdata-API-instruments_hk-example"></a>

模块：港股。来源：`rqdatac/services/basic.py` 中的 `instruments`（第 1469 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
instruments(order_book_ids, market='cn')
```

获取某个国家市场内一个或多个合约最新的详细信息。

目前仅支持中国市场。目前系统并不支持跨市场的同时调用，传入的 order_book_id list 必须属于同一国家市场，不能混合着中美两个国家市场的 order_book_id。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list。
中国市场的 order_book_id 通常类似'000001.XSHE'。需要注意，国内股票、ETF、指数合约代码分别应当以'.XSHG'或'.XSHE'结尾，前者代表上证，后者代表深证。
比如查询平安银行这个股票合约，则键入'000001.XSHE'，前面的数字部分为交易所内这个股票的合约代码，后半部分为对应的交易所代码。
期货则无此要求

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；'hk' - 香港市场

## 返回

Instrument | list[Instrument]
一个 Instrument 对象，或一个 Instrument 对象列表。属性是否可用取决于资产类型；
部分类型共用的字段在下方标明适用范围。

公共字段：

- order_book_id : str, 合约代码。股票、ETF 和指数按对应市场使用 .XSHG、.XSHE、.BJSE、.XHKG 等后缀；
  期货使用标准化合约代码，郑商所合约数字部分会补齐，例如 ZC609 转为 ZC1609；
  期货主力连续合约为品种代码加 88，例如 IF88，指数连续合约为品种代码加 99；ETF 期权可使用数字代码。

- symbol : str, 合约简称，例如股票的“平安银行”、港股的“长和”或期货的“沪深 1005”。

- type : str, 资产类型，例如 CS 为股票、ETF 为交易型开放式基金、LOF 为上市型开放式基金、
  INDX 为指数、Future 为期货、Option 为期权、Spot 为现货、Convertible 为可转债。

- exchange : str, 交易所代码。XSHG 为上交所、XSHE 为深交所、XHKG 为港交所；
  DCE、SHFE、CFFEX、CZCE、INE 分别为大商所、上期所、中金所、郑商所和上海国际能源交易中心；
  SGEX 为上海黄金交易所。

- listed_date : str, 合约上市日期。期货主力连续合约和指数连续合约为 '0000-00-00'。

部分类型共用字段：

- de_listed_date : str, 退市日期；股票、ETF、指数、期货、现货、可转债及港股适用。

- round_lot : int | float, 每手数量；股票、ETF 和港股按合约返回，A 股股票通常为 100 股；
  期货和期权为 1.0 手，不能将证券的股数单位与衍生品的手数单位混用。

- trading_hours : str, 合约最新的交易时间；股票、ETF、指数、期货、现货及港股适用。
  历史交易时段使用 get_trading_hours 查询。

- market_tplus : str, 交易制度；股票、ETF、指数、期货、期权、现货及可转债适用，
  '0' 表示 T+0，'1' 表示 T+1，以此类推。

- abbrev_symbol : str, 证券名称缩写；股票、ETF、指数和港股适用。A 股通常为拼音缩写，例如平安银行为 PAYH。

- industry_name : str, 行业分类名称；股票、ETF、指数和期货适用，具体分类以对应资产返回值为准。

- trading_code : str, 交易代码；期货和港股适用。

- board_type : str, 上市板块；股票、ETF、指数和港股适用。MainBoard 为主板，GEM 为创业板，
  SME 为中小企业板，KSH 为科创板；港股文档中的取值为 MainBoard、GEM。

- status : str, 上市状态；股票、ETF、指数和港股适用。Active 为正常上市，Delisted 为终止上市；
  内地证券还可有 TemporarySuspended（暂停上市）、PreIPO（发行配售期间）、FailIPO（发行失败）。

- underlying_order_book_id : str, 标的合约代码；期货和期权适用，期货部分品种可为空。
  股票、ETF、LOF 曾用该字段表示追踪基准，该用法已废弃，不代表期货和期权的同名字段废弃。

- underlying_symbol : str, 合约所属品种；期货和期权适用，例如 IF1005 所属品种为 IF。

- contract_multiplier : float, 合约乘数；期货和期权适用，例如沪深 300 股指期货为 300.0。
  ETF 期权保存分红调整后的最新乘数，历史值需查询对应日期的数据。

- maturity_date : str, 合约到期日；期货和期权适用。期货主力连续合约和指数连续合约为 '0000-00-00'。

股票、ETF 和指数独有字段：

- sector_code : str, 板块缩写代码，全球通用标准定义

- sector_code_name : str, 以当地语言为标准的板块代码名

- industry_code : str, 国民经济行业分类代码，具体可参考 Industry

- issue_price : float, 该证券发行价 （元）

- underlying_name 已废弃 : str, 追踪基准的合约名称。目前仅限'ETF','LOF'

- concept_names 已废弃 : str, 概念股分类，例如：'铁路基建'，'基金重仓'等

- special_type : str, 特别处理状态。'Normal' - 正常上市, 'ST' - ST 处理, 'StarST' - _ST 代表该股票正在接受退市警告, 'PT' - 代表该股票连续 3 年收入为负，将被暂停交易, 'Other' - 其他

- least_redeem : str, 最低申赎份额，仅对 ETF 基金展示

- cross_market : str, 沪深港通标识。True-支持，False-不支持。仅对港股生效

- purchasedate : str, 申购日期

- base_date : str, 基日，指数专用

- base_point : str, 基点，指数专用

- fund_type : str, 基金类型(ETF专用); 债券型 - `Bond`, 股票型 - `Stock`, 混合型 - `Hybrid`, 货币型 - `Money`, 短期理财型 - `ShortBond`, 股票指数 - `StockIndex`, 债券指数 - `BondIndex`, 联接基金 - `Related`, QDII - `QDII`

- latest_size : float, 最新基金规模（单位：元）(ETF专用)

期货独有字段：

- margin_rate : float, 期货合约的最低保证金率

- product : str, 合约种类，'Commodity'-商品期货，'Index'-股指期货，'Government'-国债期货

- start_delivery_date : str, 开始交割日

- end_delivery_date : str, 结束交割日

期权独有字段：

- strike_price : float, 期权行权价，50ETF 期权只保存分红调整后的最新数据，变动历史请参考日线数据

- option_type : str, 'C' 代表认购，'P'代表认沽

- exercise_type : str, 'E' 代表欧式期权，'A' 代表美式期权

- product_name : str, ETF 期权字母简称

港股股票和 ETF 独有字段：

- eng_symbol : str, 证券的英文名称。例如：'CKH HOLDINGS'就是长和股票的英文名称

- stock_connect : str, 沪深港通标识。; 'sh_and_sz':沪深港通''; 'sz':'深港通'; 'sh':沪港通

- a_share_id : str, 对应 A 股 order_book_id

- unique_id : str, 米筐内部编码，因为港股存在代码复用，所以米筐内部用这个编码作为合约的唯一标识。; 例如 '00933.XHKG' 会用 '00933_01.XHKG' (光汇石油) 和 '00933_02.XHKG' (非凡领越) 进行区分，unique_id 可作为 order_book_ids 参数值传入 API 区分查询

- currency : str, 货币单位，'HKD' - 港元, 'CNY' - 人民币, 'USD' - 美元

## 示例

获取单一股票合约的详细信息:

```pycon
>>> instruments('000001.XSHE')
Instrument(order_book_id='000001.XSHE', industry_code='J66', market_tplus=1, symbol='平安银行', special_type='Normal', exchange='XSHE', status='Active', type='CS', de_listed_date='0000-00-00', listed_date='1991-04-03', sector_code_name='金融', abbrev_symbol='PAYH', sector_code='Financials', round_lot=100, trading_hours='09:31-11:30,13:01-15:00', board_type='MainBoard', industry_name='货币金融服务', issue_price=40.0, citics_industry_code='40', citics_industry_name='银行')
```

获取多个股票合约的详细信息:

```pycon
>>> instruments(['000001.XSHE', '000024.XSHE'])
[Instrument(order_book_id='000001.XSHE', industry_code='J66', market_tplus=1, symbol='平安银行', special_type='Normal', exchange='XSHE', status='Active', type='CS', de_listed_date='0000-00-00', listed_date='1991-04-03', sector_code_name='金融', abbrev_symbol='PAYH', sector_code='Financials', round_lot=100, trading_hours='09:31-11:30,13:01-15:00', board_type='MainBoard', industry_name='货币金融服务',industry_name='银行'),
 Instrument(order_book_id='000024.XSHE', industry_code='K70', market_tplus=1, symbol='招商地产', special_type='Normal', exchange='XSHE', status='Delisted', type='CS', de_listed_date='2015-12-30', listed_date='1993-06-07', sector_code_name='房地产', abbrev_symbol='ZSDC', sector_code='RealEstate', round_lot=100, trading_hours='09:31-11:30,13:01-15:00', board_type='MainBoard', industry_name='房地产业')]
```
