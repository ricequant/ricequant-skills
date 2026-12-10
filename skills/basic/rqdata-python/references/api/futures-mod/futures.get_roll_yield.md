# futures.get_roll_yield

<a id="rqdata-API-futures-get_roll_yield"></a>
<a id="rqdata-API-futures-get_roll_yield-params"></a>
<a id="rqdata-API-futures-get_roll_yield-return"></a>
<a id="rqdata-API-futures-get_roll_yield-example"></a>

模块：期货。来源：`rqdatac/services/future.py` 中的 `get_roll_yield`（第 1481 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [期货口径](../../futures-conventions.md)

```python
futures.get_roll_yield(underlying_symbols, start_date=None, end_date=None, type='main_sub', rule=0, market='cn')
```

获取商品期货展期收益率数据

## 参数

**`underlying_symbols`** — `str 或 str list`

商品期货合约品种代码，支持单个品种或多个品种列表。

**`start_date`** — `int, str, datetime.date, datetime.datetime 或 pandas.Timestamp`

开始日期。默认为None，表示返回最近三个月数据。

**`end_date`** — `int, str, datetime.date, datetime.datetime 或 pandas.Timestamp`

结束日期，start_date ,end_date 不传参数时默认返回最近三个月的数据

**`type`** — `str，`

计算类型。可选值：

- 'main_sub'：基于主力合约与次主力合约计算展期收益率（默认）

- 'near_main'：基于近月合约与主力合约计算展期收益率

**`rule`** — `int`

主力合约选取规则。与api: get_dominant中的rule意义一致。

**`market`** — `str`

市场代码。默认为'cn'（中国市场）。

## 返回

pandas.DataFrame，多索引DataFrame（索引为[underlying_symbol, date]），包含以下字段：

- underlying_symbol：品种代码

- date：交易日期

- from_contract：滚动前的合约代码

- to_contract：滚动后的合约代码

- yield：展期收益率（小数形式，如0.05表示5%）

- annualized_yield：自然日年化展期收益率

- annualized_yield_trading：交易日年化展期收益率

## 示例

获取螺纹钢主力-次主力展期收益率

```pycon
>>> df = get_roll_yield('RB', '2023-01-01', '2023-12-31')
```

获取多个品种的近月-主力展期收益率

```pycon
>>> df = get_roll_yield(['RB', 'HC'], type='near_main')
```
