# econ.get_cftc_position

<a id="rqdata-API-econ-get_cftc_position"></a>
<a id="rqdata-API-econ-get_cftc_position-parameters"></a>
<a id="rqdata-API-econ-get_cftc_position-return"></a>
<a id="rqdata-API-econ-get_cftc_position-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `get_cftc_position`（第 792 行）。

```python
econ.get_cftc_position(products=None, participant_type=None, start_date=None, end_date=None, fields=None)
```

获取美国商品期货交易委员会持仓数据

## 参数

**`products`** — `str | list[str], optional`

商品中文名称，默认返回全部。

**`participant_type`** — `str | list[str], optional`

持仓参与者类别，默认返回全部。可选值：commercial, non_commercial

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`fields`** — `str | list[str], optional`

返回字段，默认返回全部。可选字段：
long_position, short_position, net_position,
long_position_change, short_position_change, net_position_change

## 返回

pandas.DataFrame
MultiIndex DataFrame，index 为 participant_type, product, info_date，包含以下字段：

- long_position : float, 多头持仓

- short_position : float, 空头持仓

- net_position : float, 净持仓

- long_position_change : float, 多头持仓变化

- short_position_change : float, 空头持仓变化

- net_position_change : float, 净持仓变化

## 示例

```pycon
>>> econ.get_cftc_position(["黄金", "欧元"], "commercial", "2026-06-01", "2026-06-30")
```
