# options.get_contracts

<a id="rqdata-API-options-get-contract-property"></a>
<a id="rqdata-API-options-get-contract-property-params"></a>
<a id="rqdata-API-options-get-contract-property-return"></a>
<a id="rqdata-API-options-get-contract-property-example"></a>

模块：期权。来源：`rqdatac/services/options.py` 中的 `get_contracts`（第 203 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [期权口径](../../options-conventions.md)

```python
options.get_contracts(underlying, option_type=None, maturity=None, strike=None, trading_date=None)
```

筛选期权合约

## 参数

**`underlying`** — `str`

期权标的。可以填写 'M' 代表期货品种的字母；也可填写'M1901' 这种具体合约代码。只支持单一品种或合约代码输入

**`option_type`** — `str, optional`

'C' 代表认购期权；'P' 代表认沽期权合约。默认返回全部类型

**`maturity`** — `str | int, optional`

到期月份。例如 1811 代表期权 18 年 11 月到期（而不是标的期货的到期时间）。默认返回全部到期月份

**`strike`** — `float, optional`

行权价。查询时向左靠档匹配（例如，当前最高行权价是 1000，则输入大于 1000 的行权价都会向左靠档至 1000）。默认返回全部行权价

**`trading_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询日期。默认返回全部数据

## 返回

list[str]
返回符合条件的期权 order_book_id list；如果无符合条件期权则返回[] 空 list

## 示例

查询铜期权 2019 年 2 月到期行权价是 52000 的期权

```pycon
>>> options.get_contracts(underlying='CU', maturity='1902', strike=52000)
['CU1903P52000', 'CU1903C52000']
```

查询 50ETF 期权 2016-11-29 这一天行权价是 2.006 的期权合约

```pycon
>>> options.get_contracts(underlying='510050.XSHG', strike=2.006, trading_date='20161129')
['10000615', '10000620']
```
