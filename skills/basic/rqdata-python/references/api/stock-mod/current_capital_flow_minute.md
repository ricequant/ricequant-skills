# current_capital_flow_minute

<a id="rqdata-API-current_capital_flow_minute"></a>
<a id="rqdata-API-current_capital_flow_minute-params"></a>
<a id="rqdata-API-current_capital_flow_minute-return"></a>
<a id="rqdata-API-current_capital_flow_minute-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/get_capital_flow.py` 中的 `current_capital_flow_minute`（第 261 行）。

```python
current_capital_flow_minute(order_book_ids, market='cn')
```

获取最近的分钟资金流数据

获取当日某只股票或股票列表的最近一分钟资金流入流出信息，无法获取历史。该 API 基于 level 1 数据合成，所以暂且不对资金量（大中小）作主观分类

## 参数

**`order_book_ids`** — `str | list[str]`

股票代码or股票代码列表, 如'000001.XSHE'

**`market`** — `str, optional`

默认是中国市场('cn')

## 返回

pandas.DataFrame | None
索引为 (order_book_id, datetime)。

- buy_volume : integer, 主动买的股数

- buy_value : integer, 主动买的合计金额

- sell_volume : integer, 主动卖的股数

- sell_value : integer, 主动卖的合计金额

## 示例

交易时段的返回示例，仅展示前两条记录；无数据时返回 None。

```pycon
>>> rqdatac.current_capital_flow_minute(['000001.XSHE', '600000.XSHG'])
                              buy_volume  buy_value  sell_volume  sell_value
order_book_id datetime
000001.XSHE   2024-09-19 11:30:00   55400.0   542977.0      51500.0    504757.0
600000.XSHG   2024-09-19 11:30:00   28200.0   238271.0       9600.0     81092.0
```
