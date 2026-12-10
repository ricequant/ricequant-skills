# econ.get_lme_inventory

<a id="rqdata-API-econ-get_lme_inventory"></a>
<a id="rqdata-API-econ-get_lme_inventory-parameters"></a>
<a id="rqdata-API-econ-get_lme_inventory-return"></a>
<a id="rqdata-API-econ-get_lme_inventory-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `get_lme_inventory`（第 745 行）。

```python
econ.get_lme_inventory(products=None, start_date=None, end_date=None, fields=None)
```

获取伦敦金属交易所库存数据

## 参数

**`products`** — `str | list[str], optional`

商品中文名称，默认返回全部。

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`fields`** — `str | list[str], optional`

返回字段，默认返回全部。可选字段：
inventory_ton, registered_warrant_ton, cancelled_warrant_ton

## 返回

pandas.DataFrame
MultiIndex DataFrame，index 为 product, date，包含以下字段：

- inventory_ton : float, 库存量（吨）

- registered_warrant_ton : float, 注册仓单（吨）

- cancelled_warrant_ton : float, 注销仓单（吨）

## 示例

```pycon
>>> econ.get_lme_inventory(["铜"], "2026-06-01", "2026-06-30")
```
