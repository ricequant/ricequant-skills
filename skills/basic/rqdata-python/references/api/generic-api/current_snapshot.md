# current_snapshot

<a id="rqdata-API-current_snapshot"></a>
<a id="rqdata-API-current_snapshot-params"></a>
<a id="rqdata-API-current_snapshot-return"></a>
<a id="rqdata-API-current_snapshot-example"></a>

模块：通用行情、资产与交易日历。来源：`rqdatac/services/live.py` 中的 `current_snapshot`（第 25 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [Bar/Tick 行情字段](../../market-data-fields.md)

```python
current_snapshot(order_book_ids, market='cn')
```

获取某一合约当前的 LEVEL1 行情快照，支持集合竞价数据获取。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list。

**`market`** — `str, optional`

默认是中国市场('cn')，目前仅支持中国市场

## 返回

Tick | list[Tick]
单个合约返回 Tick 对象，多个合约返回 Tick 对象列表。
order_book_id、datetime 是对象属性；盘口使用 asks、ask_vols、bids、bid_vols 列表。
trading_phase_code 表示交易状态；现货 close、settlement 为当日收盘价、结算价，适用限制见字段文档。
字段含义、类型及适用范围参见[Bar/Tick 行情字段](../../market-data-fields.md)。

## 示例

获取期权合约 90000337 当前快照数据

```pycon
>>> current_snapshot('90000337')
Tick(ask_vols: [1, 1, 1, 10, 1], asks: [0.5119, 0.517, 0.5206, 0.5207, 0.522], bid_vols: [1, 1, 1, 1, 1], bids: [0.5007, 0.4967, 0.4926, 0.492, 0.4897], datetime: 2021-03-09 15:02:00, high: 0.6316, iopv: nan, last: 0.5118, limit_down: 0.1144, limit_up: 1.128, low: 0.5118, open: 0.6057, open_interest: 266, order_book_id: 90000337, prev_close: 0.6344, prev_iopv: nan, prev_settlement: 0.6212, total_turnover: 160569, trading_phase_code: T, volume: 27)
```

获取某一股票当前快照数据

```pycon
>>> current_snapshot('000001.XSHE')
Tick(ask_vols: [25400, 15500, 12300, 39985, 16200], asks: [13.7, 13.71, 13.72, 13.73, 13.74], bid_vols: [1050, 9300, 172301, 691800, 579400], bids: [13.69, 13.68, 13.67, 13.66, 13.65], datetime: 2020-07-24 11:30:00, high: 13.99, iopv: nan, last: 13.69, low: 13.66, open: 13.97, open_interest: None, order_book_id: 000001.XSHE, prev_close: 14.01, prev_iopv: nan, prev_settlement: None, total_turnover: 1199992014, trading_phase_code: T, volume: 86853387)
```
