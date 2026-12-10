# futures.get_contract_multiplier

<a id="rqdata-API-futures-get_contract_multiplier"></a>
<a id="rqdata-API-futures-get_contract_multiplier-params"></a>
<a id="rqdata-API-futures-get_contract_multiplier-return"></a>
<a id="rqdata-API-futures-get_contract_multiplier-example"></a>

模块：期货。来源：`rqdatac/services/future.py` 中的 `get_contract_multiplier`（第 357 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [期货口径](../../futures-conventions.md)

```python
futures.get_contract_multiplier(underlying_symbols, start_date=None, end_date=None, market='cn')
```

获取期货品种的合约乘数。

## 参数

**`underlying_symbols`** — `str | list[str]`

期货合约品种

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，不传入时返回所有数据

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，不传入时返回所有数据

**`market`** — `str, optional`

目前只支持中国市场 ('cn')

## 返回

pandas.DataFrame
索引为 (underlying_symbol, date)。
包含数据列：

- exchange : str - 期货品种对应交易所

- contract_multiplier : str - 合约乘数

## 示例

```pycon
>>> futures.get_contract_multiplier(['FB','I'], start_date='20191128', end_date='20191203', market='cn')
                                  exchange  contract_multiplier
underlying_symbol   date
FB                2019-11-28        DCE           500.0
                  2019-11-29        DCE           500.0
                  2019-12-02        DCE           10.0
                  2019-12-03        DCE           10.0
I                 2019-11-28        DCE           100.0
                  2019-11-29        DCE           100.0
                  2019-12-02        DCE           100.0
                  2019-12-03        DCE           100.0
```
