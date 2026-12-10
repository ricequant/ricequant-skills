# futures.get_current_basis

<a id="rqdata-API-futures-get_current_basis"></a>
<a id="rqdata-API-futures-get_current_basis-params"></a>
<a id="rqdata-API-futures-get_current_basis-return"></a>
<a id="rqdata-API-futures-get_current_basis-example"></a>

模块：期货。来源：`rqdatac/services/future.py` 中的 `get_current_basis`（第 431 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [期货口径](../../futures-conventions.md)

```python
futures.get_current_basis(order_book_ids, dividend_adjusted=False, market='cn')
```

获取股指期货实时升贴水数据。

实时升贴水基于 current_snapshot 计算，计算逻辑同 get_basis。
注：每日 15 点 30 分股指期货结算价更新后，实时升贴水用结算价计算

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`dividend_adjusted`** — `bool, optional`

是否进行分红调整，默认为 False

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pandas.DataFrame
索引为 order_book_id。
DataFrame，包含如下字段：

- datetime : pandas.Timestamp - 最新一行 tick 的时间戳

- index : str - 指数合约

- index_px : float - 指数最新价格

- future_px : float - 期货最新价格

- basis : float - 升贴水，等于期货合约收盘价- 对应指数收盘价

- basis_rate : float - 升贴水率(%)，（期货合约收盘价- 对应指数收盘价）*100/对应指数收盘价

- basis_annual_rate : float - 年化升贴水率（%), basis_rate *(250/合约到期剩余交易日）

## 示例

获取 IF2403 的实时升贴水数据

```pycon
>>> futures.get_current_basis('IF2403')
                     index                datetime   index_px  future_px   basis  basis_rate  basis_annual_rate
order_book_id
IF2403         000300.XSHG 2024-02-26 15:23:08.200  3453.3585     3445.4 -7.9585   -0.230457            -4.1153
```
