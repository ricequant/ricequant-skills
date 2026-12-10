# futures.get_warehouse_stocks

<a id="rqdata-API-futures-get_warehouse_stocks"></a>
<a id="rqdata-API-futures-get_warehouse_stocks-params"></a>
<a id="rqdata-API-futures-get_warehouse_stocks-return"></a>
<a id="rqdata-API-futures-get_warehouse_stocks-example"></a>

模块：期货。来源：`rqdatac/services/future.py` 中的 `get_warehouse_stocks`（第 286 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [期货口径](../../futures-conventions.md)

```python
futures.get_warehouse_stocks(underlying_symbols, start_date=None, end_date=None, market='cn')
```

获取期货某品种的注册仓单数据。

## 参数

**`underlying_symbols`** — `str | list[str]`

期货合约品种

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，start_date ,end_date 不传参数时默认返回最近一年的数据

**`market`** — `str, optional`

目前只支持中国市场 ('cn')

## 返回

pandas.DataFrame
包含字段：

- on_warrant : float - 注册仓单量

- exchange : str - 期货品种对应交易所

- effective_forecast : float - 有效预报。仅支持郑商所（CZCE）合约

- warrant_units : str - 仓单单位。仅支持郑商所（CZCE）合约

- deliverable : float - 符合交割品质的货物数量。仅支持上期所（SHFE）合约

## 示例

```pycon
>>> futures.get_warehouse_stocks('CF',start_date=20191201,end_date=20191205)
                            on_warrant exchange  effective_forecast  warrant_units   deliverable
date     underlying_symbol
20191202 CF                      19425     CZCE                4753              8          NaN
20191203 CF                      19921     CZCE                4696              8          NaN
20191204 CF                      19997     CZCE                5005              8          NaN
20191205 CF                      20603     CZCE                4752              8          NaN
```
