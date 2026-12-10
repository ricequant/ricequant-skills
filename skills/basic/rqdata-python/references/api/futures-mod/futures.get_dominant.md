# futures.get_dominant

<a id="rqdata-API-futures-get_dominant"></a>
<a id="rqdata-API-futures-get_dominant-params"></a>
<a id="rqdata-API-futures-get_dominant-return"></a>
<a id="rqdata-API-futures-get_dominant-example"></a>

模块：期货。来源：`rqdatac/services/future.py` 中的 `get_dominant`（第 50 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [期货口径](../../futures-conventions.md)

```python
futures.get_dominant(underlying_symbol, start_date=None, end_date=None, rule=0, rank=1, market='cn')
```

获取某一期货品种一段时间的主力合约列表。

合约首次上市时，以当日收盘同品种持仓量最大者作为从第二个交易日开始的主力合约

## 参数

**`underlying_symbol`** — `str`

期货合约品种，例如沪深 300 股指期货为'IF'

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，默认为期货品种最早上市日期后一交易日

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，默认为当前日期

**`rule`** — `int, optional`

主力合约选取规则。
默认 rule=0，当同品种其他合约持仓量在收盘后超过当前主力合约 1.1 倍时，从第二个交易日开始进行主力合约的切换。每个合约只能做一次主力/次主力合约，不会重复出现。针对股指期货，只在当月和次月选择主力合约。
当 rule=1 时，主力/次主力合约的选取只考虑最大/第二大昨仓这个条件。
当 rule=2 时，采用昨日成交量与持仓量同为最大/第二大的合约为当日主力/次主力。
当 rule=3 时，在 rule=0 选取规则上，考虑在最后一个交易日不能成为主力/次主力合约。

**`rank`** — `int, optional`

默认 rank=1。
1-主力合约（支持所有期货）
2-次主力合约（支持所有期货；针对股指期货，需满足 **rule=1** 或 **rule=2**）
3-次次主力合约（支持所有期货；针对股指期货，需满足 **rule=1** 或 **rule=2**）

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pandas.Series
主力合约代码列表

## 示例

获取某一天的主力合约代码

```pycon
>>> futures.get_dominant('IF', '20160801')
date
20160801    IF1608
```

获取从上市到某天之间的主力合约代码

```pycon
>>> futures.get_dominant('IC', end_date='20150501')
date
20150417    IC1505
20150420    IC1505
20150421    IC1505
20150422    IC1505
20150423    IC1505
20150424    IC1505
20150427    IC1505
20150428    IC1505
20150429    IC1505
20150430    IC1505
20150501    IC1505
```
