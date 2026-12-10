# fund.get_fee

<a id="rqdata-API-fund-get_fee"></a>
<a id="rqdata-API-fund-get_fee-params"></a>
<a id="rqdata-API-fund-get_fee-return"></a>
<a id="rqdata-API-fund-get_fee-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_fee`（第 2442 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_fee(order_book_ids, fee_type=None, charge_type='front', date=None, market_type='otc', market='cn')
```

获取基金费率信息

## 参数

**`order_book_ids`** — `str | list[str]`

基金order_book_id, str or list

**`fee_type`** — `str | list[str], optional`

费率类型，默认返回所有

**`charge_type`** — `str, optional`

前后端费率，取值为 'front' 或 'back'（默认 'front'）

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

日期

**`market_type`** — `str, optional`

场内/场外费率，可选 'exchange' 或 'otc'（默认 'otc'）

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 (order_book_id, fee_type)。
包含以下数据列：

- fee_ratio : float, 费率比例

- fee_value : float, 费率绝对值

- inv_floor : float, 最小投资金额

- inv_cap : float, 最大投资金额

- share_floor : float, 最小份额

- share_cap : float, 最大份额

- holding_period_floor : int, 最短持有期（天）

- holding_period_cap : int, 最长持有期（天）

- return_floor : float, 收益下限

- return_cap : float, 收益上限

## 示例

```pycon
>>> fund.get_fee('000001')
                     fee_ratio  fee_value  inv_floor    inv_cap  share_floor   share_cap  holding_period_floor  holding_period_cap  return_floor  return_cap
order_book_id fee_type
000001        purchase_fee        0.015        0.0        NaN          NaN          NaN                   NaN                 NaN           NaN           NaN
000001        redemption_fee      0.005        0.0        NaN          1.0     1000000.0                  30.0               365.0         NaN
```
