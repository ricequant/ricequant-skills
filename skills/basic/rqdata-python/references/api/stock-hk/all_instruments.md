# all_instruments

<a id="rqdata-API-all_instruments_hk"></a>
<a id="rqdata-API-all_instruments_hk-params"></a>
<a id="rqdata-API-all_instruments_hk-return"></a>
<a id="rqdata-API-all_instruments_hk-example"></a>

模块：港股。来源：`rqdatac/services/basic.py` 中的 `all_instruments`（第 1633 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
all_instruments(type=None, date=None, market='cn', **kwargs)
```

获取某个国家市场的所有合约信息。

使用者可以通过这一方法很快地对合约信息有一个快速了解，目前仅支持中国市场。
可传入date筛选指定日期的合约，返回的 instrument 数据为合约的最新情况。

## 参数

**`type`** — `str | list[str], optional`

需要查询合约类型，例如：type='CS'代表股票。默认是所有类型

- 'CS' : Common Stock, 即股票

- 'ETF' : Exchange Traded Fund, 即交易所交易基金

- 'LOF' : Listed Open-Ended Fund，即上市型开放式基金 （以下分级基金已并入）

- 'INDX' : Index, 即指数

- 'Future' : Futures，即期货，包含股指、国债和商品期货

- 'Spot' : Spot，即现货，目前包括上海黄金交易所现货合约

- 'Option' : 期权，包括目前国内已上市的全部期权合约

- 'Convertible' : 沪深两市场内有交易的可转债合约

- 'Repo' : 沪深两市交易所交易的回购合约

- 'REITs' : 不动产投资信托基金

- 'FUND' : 包括ETF, LOF, REITs后的其他基金

- FutureArbitrage : 期货套利合约


**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

指定日期，筛选指定日期可交易的合约

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；'hk' - 香港市场

## 返回

pandas.DataFrame
所有合约的基本信息。

## 示例

获取中国内地市场所有合约的基础信息:

```pycon
>>> all_instruments()
    abbrev_symbol order_book_id  sector_code symbol
0 XJDQ 000400.XSHE   Industrials     许继电气
1 HXN     002582.XSHE   ConsumerStaples 好想你
2 NFGF 300004.XSHE   Industrials     南风股份
3 FLYY 002357.XSHE   Industrials     富临运业
...
```

获取中国内地市场所有 LOF 基金的基础信息:

```pycon
>>> all_instruments(type='LOF')
    abbrev_symbol order_book_id product sector_code  symbol
0 CYGA 150303.XSHE null null 华安创业板50A
1 JY500A 150088.XSHE null null 金鹰500A
2 TD500A 150053.XSHE null null 泰达稳健
3 HS500A 150110.XSHE null null 华商500A
4 QSAJ 150235.XSHE null null 鹏华证券A
...
```
