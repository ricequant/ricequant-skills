# get_exchange_rate

<a id="rqdata-API-get_exchange_rate_hk"></a>
<a id="rqdata-API-get_exchange_rate_hk-params"></a>
<a id="rqdata-API-get_exchange_rate_hk-return"></a>
<a id="rqdata-API-get_exchange_rate_hk-example"></a>

模块：港股。来源：`rqdatac/services/market_data.py` 中的 `get_exchange_rate`（第 777 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
get_exchange_rate(start_date=None, end_date=None, fields=None)
```

获取汇率信息


**`start_date`**：开始日期, 如 '2013-01-04' (Default value = None)

**`end_date`**：结束日期, 如 '2014-01-04' (Default value = None)

**`fields`**：str or list 返回 字段名称:currency_pair、bid_referrence_rate、ask_referrence_rate、middle_referrence_rate
    bid_settlement_rate_sh、ask_settlement_rate_sh、bid_settlement_rate_sz、ask_settlement_rate_sz

## 返回

pandas.DataFrame | None
索引为 date。
索引项说明：date（pandas.Timestamp, 时间戳）。
查询结果；无数据时返回 None。

- currency_pair : str, 货币对。返回值见下方，如'HKDCNY'表示 1 港币对应的人民币

- middle_referrence_rate : str, 中间价，香港金融管理局披露值，月更新

- bid_referrence_rate : str, 买入参考汇率，上交所和深交所披露值，日更新 (仅限 HKDCNY)

- ask_referrence_rate : str, 卖出参考汇率，上交所和深交所披露值，日更新 (仅限 HKDCNY)

- bid_settlement_rate_sh : str, 买入结算汇率-沪港通，盘后更新 (仅限 HKDCNY)

- ask_settlement_rate_sh : str, 卖出结算汇率-沪港通，盘后更新 (仅限 HKDCNY)

- bid_settlement_rate_sz : str, 买入结算汇率-深港通，盘后更新 (仅限 HKDCNY)

- ask_settlement_rate_sz : str, 卖出结算汇率-深港通，盘后更新 (仅限 HKDCNY)

## 示例

```pycon
>>> rqdatac.get_exchange_rate(
...     start_date='2025-01-02',
...     end_date='2025-01-06',
...     fields=['currency_pair', 'middle_referrence_rate'],
... )
           currency_pair  middle_referrence_rate
date
2025-01-02        HKDAUD                  0.2071
2025-01-02        HKDCAD                  0.1850
...
```
