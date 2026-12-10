# econ.get_metal_etf_holding

<a id="rqdata-API-econ-get_metal_etf_holding"></a>
<a id="rqdata-API-econ-get_metal_etf_holding-parameters"></a>
<a id="rqdata-API-econ-get_metal_etf_holding-return"></a>
<a id="rqdata-API-econ-get_metal_etf_holding-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `get_metal_etf_holding`（第 697 行）。

```python
econ.get_metal_etf_holding(etf=None, start_date=None, end_date=None, fields=None)
```

获取金属 ETF 持仓数据

## 参数

**`etf`** — `str | list[str], optional`

ETF 名称，默认返回全部。可选值：SPDR_GOLD_TRUST, ISHARES_SILVER_TRUST

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`fields`** — `str | list[str], optional`

返回字段，默认返回全部。可选字段：total_inventory, inventory_change, total_value_usd

## 返回

pandas.DataFrame
MultiIndex DataFrame，index 为 etf, date，包含以下字段：

- product : str, 商品中文名称

- total_inventory : float, 总持仓

- inventory_change : float, 库存变化

- total_value_usd : float, 总价值（美元）

## 示例

```pycon
>>> econ.get_metal_etf_holding(["SPDR_GOLD_TRUST"], "2026-06-01", "2026-06-30")
```
