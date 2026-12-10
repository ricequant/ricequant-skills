# econ.get_oil_price

<a id="rqdata-API-econ-get_oil_price"></a>
<a id="rqdata-API-econ-get_oil_price-param"></a>
<a id="rqdata-API-econ-get_oil_price-return"></a>
<a id="rqdata-API-econ-get_oil_price-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `get_oil_price`（第 347 行）。

```python
econ.get_oil_price(start_date=None, end_date=None)
```

获取汽柴油价格调整数据

## 参数

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

## 返回

pandas.DataFrame
索引项说明：date（pandas.Timestamp, 调价日期）。
index为date，包含以下数据列：

- gasoline : float, 汽油价格

- diesel : float, 柴油价格

## 示例

```pycon
>>> econ.get_oil_price("2025-01-01", "2026-06-01")
            gasoline  diesel
date
2025-01-16      7.39    6.95
2025-02-06      7.54    7.09
```
