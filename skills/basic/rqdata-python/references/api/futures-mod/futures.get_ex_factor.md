# futures.get_ex_factor

<a id="rqdata-API-futures-get_ex_factor"></a>
<a id="rqdata-API-futures-get_ex_factor-params"></a>
<a id="rqdata-API-futures-get_ex_factor-return"></a>
<a id="rqdata-API-futures-get_ex_factor-example"></a>

模块：期货。来源：`rqdatac/services/future.py` 中的 `get_ex_factor`（第 755 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [期货口径](../../futures-conventions.md)

```python
futures.get_ex_factor(underlying_symbols, start_date=None, end_date=None, adjust_method='prev_close_spread', rule=0, rank=1, market='cn')
```

获取期货主力连续合约复权因子数据。

## 参数

**`underlying_symbols`** — `str | list[str]`

品种代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期 ，不传入时返回全部

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期 ，不传入时返回全部

**`adjust_method`** — `str, optional`

复权方法
'prev_close_spread'：基于主力合约切换前一个交易日收盘价价差进行复权
'open_spread'：基于主力合约切换当日开盘价价差进行复权
'prev_close_ratio'：基于主力合约切换前一个交易日收盘价比例进行复权
'open_ratio'：基于主力合约切换当日开盘价比例进行复权'
默认为'prev_close_spread'

**`rule`** — `int, optional`

主力合约选取规则。
默认 rule=0，当同品种其他合约持仓量在收盘后超过当前主力合约 1.1 倍时，从第二个交易日开始进行主力合约的切换。每个合约只能做一次主力/次主力合约，不会重复出现。针对股指期货，只在当月和次月选择主力合约。
当 rule=1 时，主力/次主力合约的选取只考虑最大/第二大昨仓这个条件。
当 rule=2 时，采用昨日成交量与持仓量同为最大/第二大的合约为当日主力/次主力。
当 rule=3 时，在 rule=0 选取规则上，考虑在最后一个交易日不能成为主力/次主力合约。

**`rank`** — `int, optional`

默认 rank=1
1-主力合约（支持所有期货）
2-次主力合约（支持所有期货；针对股指期货，需满足 **rule=1** 或 **rule=2**）
3-次次主力合约（支持所有期货；针对股指期货，需满足 **rule=1** 或 **rule=2**）

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场

## 返回

pandas.DataFrame
索引为 ex_date
包含了复权因子的日期和对应的各项数值：

- underlying_symbol: str - 品种代码

- ex_factor : float - 复权因子

- ex_cum_factor : float - 累计复权因子

- ex_end_date : pandas.Timestamp - 复权因子所在期的截止日期

## 示例

```pycon
>>> futures.get_ex_factor(underlying_symbols='IF', start_date=20210601, end_date=20210902,adjust_method='prev_close_spread', market='cn')
        underlying_symbol  ex_factor ex_end_date  ex_cum_factor
ex_date
2010-04-16                IF        0.0  2010-05-17            0.0
2010-05-18                IF       -3.4  2010-06-17           -3.4
2010-06-18                IF      -18.4  2010-07-14          -21.8
...
```
