# futures.get_contracts

<a id="rqdata-API-futures-get_contracts"></a>
<a id="rqdata-API-futures-get_contracts-params"></a>
<a id="rqdata-API-futures-get_contracts-return"></a>
<a id="rqdata-API-futures-get_contracts-example"></a>

模块：期货。来源：`rqdatac/services/basic.py` 中的 `get_contracts`（第 1979 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [期货口径](../../futures-conventions.md)

```python
futures.get_contracts(underlying_symbol, date=None, market='cn')
```

获取指定期货品种在指定日期可交易的合约列表

返回值按到期月份排序

## 参数

**`underlying_symbol`** — `str`

期货合约品种，例如沪深 300 股指期货为'IF'

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询日期，默认为当日

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

list[str]
可交易的 order_book_id list

## 示例

```pycon
>>> futures.get_contracts('IF', '20160801')
['IF1608', 'IF1609', 'IF1612', 'IF1703']
```
