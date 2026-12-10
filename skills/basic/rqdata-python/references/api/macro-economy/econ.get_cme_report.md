# econ.get_cme_report

<a id="rqdata-API-econ-get_cme_report"></a>
<a id="rqdata-API-econ-get_cme_report-parameters"></a>
<a id="rqdata-API-econ-get_cme_report-return"></a>
<a id="rqdata-API-econ-get_cme_report-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `get_cme_report`（第 629 行）。

```python
econ.get_cme_report(products=None, position_types=None, start_date=None, end_date=None, fields=None)
```

获取芝加哥商业交易所成交量和持仓数据

## 参数

**`products`** — `str | list[str], optional`

商品中文名称，默认返回全部。

**`position_types`** — `str | list[str], optional`

仓位类型，默认返回全部。可选值：futures, options, call, put

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`fields`** — `str | list[str], optional`

返回字段，默认返回全部。可选字段：
electronic_trading_contracts, open_outcry_contracts, block_trade_contracts, volume, open_interest,
open_interest_change

## 返回

pandas.DataFrame
MultiIndex DataFrame，index 为 product, position_type, date，包含以下字段：

- electronic_trading_contracts : float, 电子交易合约数

- open_outcry_contracts : float, 场内交易合约数

- block_trade_contracts : float, 场外交易合约数

- volume : float, 成交量

- open_interest : float, 持仓量

- open_interest_change : float, 持仓变化

## 示例

```pycon
>>> econ.get_cme_report(
...     products=['黄金', '纽约原油'],
...     position_types=['futures'],
...     start_date='2026-06-01',
...     end_date='2026-06-30',
... )
                                  electronic_trading_contracts  open_outcry_contracts  block_trade_contracts    volume  open_interest  open_interest_change
product date       position_type
黄金      2026-06-01 futures                            126069.0                    NaN                 2534.0  128603.0       326341.0                -240.0
        2026-06-02 futures                            108747.0                    NaN                 1445.0  110192.0       326052.0                -289.0
...
```
