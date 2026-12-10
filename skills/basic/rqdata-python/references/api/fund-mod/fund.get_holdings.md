# fund.get_holdings

<a id="rqdata-API-fund-get_holdings"></a>
<a id="rqdata-API-fund-get_holdings-params"></a>
<a id="rqdata-API-fund-get_holdings-return"></a>
<a id="rqdata-API-fund-get_holdings-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_holdings`（第 482 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_holdings(order_book_ids, date=None, market='cn', **kwargs)
```

从指定日期回溯，获取最近的基金持仓信息。

## 参数

**`order_book_ids`** — `str | list[str]`

基金合约代码

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询日期，回溯获取距离指定日期最近的持仓数据。如不指定日期，则获取所有日期的持仓数据

**`market`** — `str, optional`

默认是中国内地市场('cn') 。


**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

通过 **kwargs 传入的查询开始日期。须与 end_date 同时指定，且不能与 date 同时使用。

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

通过 **kwargs 传入的查询结束日期。与 start_date 指定持仓报告期范围；均不传入时不限制日期范围。

## 返回

pandas.DataFrame
索引为 (fund_id, date), date 为报告期。
包含以下数据列：

- order_book_id : str, 持仓合约代码，如股票持仓、债券持仓等合约代码

- weight : float, 持仓百分比

- release_date : pandas.Timestamp, 公告发布日

- shares : float, 持仓股数（如股票单位：1 股，债券为 NaN）

- market_value : float, 持仓市值（单位：元，债券为 NaN）

- symbol : str, 持仓简称

- type : str, 持仓资产类别大类，股票 - `Stock`，债券 - `Bond`，基金 - `Fund`，权证 - `Warrant`, 期权 - `Futures`，其他 - `Other`

- category : str, 持仓资产类别细类 （如：category='Hshare'港股，category='Ashare'A 股均属于 type='Stock' ）

## 示例

```pycon
>>> fund.get_holdings('000001',20190930)
               order_book_id  weight      shares  ...   type         category       symbol
fund_id date                                          ...
000001  2019-09-30  101564021.IB  0.0221   1000000.0  ...   Bond    CorporateBond  15华能集MTN002
000001  2019-09-30   128016.XSHE  0.0001      4172.0  ...   Bond  ConvertibleBond         雨虹转债
...
```

按报告期范围查询：

```pycon
>>> fund.get_holdings('000001', start_date='2019-01-01', end_date='2019-12-31')
                   order_book_id  weight     shares  ...         category       symbol release_date
fund_id date                                         ...
000001  2019-03-31  101564021.IB  0.0204  1000000.0  ...    CorporateBond  15华能集MTN002   2019-04-20
        2019-03-31   128016.XSHE  0.0001     4166.0  ...  ConvertibleBond         雨虹转债   2019-04-20
...
```
