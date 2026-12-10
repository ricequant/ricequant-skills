# convertible.get_indicators

<a id="rqdata-API-convertible-get_indicators"></a>
<a id="rqdata-API-convertible-get_indicators-params"></a>
<a id="rqdata-API-convertible-get_indicators-return"></a>
<a id="rqdata-API-convertible-get_indicators-example"></a>

模块：可转债。来源：`rqdatac/services/convertible.py` 中的 `get_indicators`（第 939 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
convertible.get_indicators(order_book_ids, start_date=None, end_date=None, fields=None)
```

获取可转债衍生指标

## 参数

**`order_book_ids`** — `str | list[str]`

可转债合约代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

查询开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

查询结束日期，start_date ,end_date 不传参数时默认返回最近3个月数据

**`fields`** — `str | list[str], optional`

查询字段，默认返回所有字段。可选字段：
'conversion_coefficient', 'conversion_value', 'conversion_premium',
'yield_to_maturity', 'yield_to_maturity_pretax', 'yield_to_put', 'yield_to_put_pretax',
'double_low_factor', 'call_trigger_price', 'put_trigger_price',
'conversion_price_reset_trigger_price', 'turnover_rate', 'remaining_size',
'convertible_market_cap_ratio', 'pb_ratio', 'put_qualified_days', 'call_qualified_days',
'min_days_to_call', 'conversion_price_reset_qualified_days', 'put_status', 'call_status',
'conversion_price_reset_status', 'pure_bond_value_1', 'pure_bond_value_premium_1',
'iv', 'delta', 'theta', 'gamma', 'vega'

## 返回

pd.DataFrame
Multi-index DataFrame (index: order_book_id, date)，包含以下可选字段：

- conversion_coefficient : float - 转股系数

- conversion_value : float - 转股价值

- conversion_premium : float - 转股溢价率

- yield_to_maturity : float - 税后到期收益率

- yield_to_maturity_pretax : float - 税前到期收益率

- yield_to_put : float - 税后回售收益率

- yield_to_put_pretax : float - 税前回售收益率

- double_low_factor : float - 双低指标

- call_trigger_price : float - 赎回触发价

- put_trigger_price : float - 回售触发价

- conversion_price_reset_trigger_price : float - 下修触发价

- turnover_rate : float - 换手率

- remaining_size : float - 剩余规模（元）

- convertible_market_cap_ratio : float - 转债市值占比

- pb_ratio : float - 市净率

- put_qualified_days : float - 回售已满足天数

- call_qualified_days : float - 赎回已满足天数

- min_days_to_call : float - 至少还需几天满足强赎

- conversion_price_reset_qualified_days : float - 转股价下修已满足天数

- put_status : float - 回售条款满足状态

- call_status : float - 强赎条款满足状态

- conversion_price_reset_status : float - 下修条款满足状态

- pure_bond_value_1 : float - 纯债价值

- pure_bond_value_premium_1 : float - 纯债溢价率

- iv : float - 隐含波动率

- delta : float - delta

- theta : float - theta

- gamma : float - gamma

- vega : float - vega

- pure_bond_value_premium : float - deprecate

- pure_bond_value_premium_pretax : float - deprecate

- pure_bond_value : float - deprecate

- pure_bond_value_pretax : float - deprecate

## 示例

获取指定日期可转债列表衍生指标数据

```pycon
>>> convertible.get_indicators(['110031.XSHG','110033.XSHG'],start_date=20200803, end_date=20200803)
  call_qualified_days call_status call_trigger_price conversion_coefficient conversion_premium ...
order_book_id date
110031.XSHG 2020-08-03 0 1 28.028 4.638219 0.323528 ...
110033.XSHG 2020-08-03 0 1 9.347 13.908206 0.153650 ...
```
