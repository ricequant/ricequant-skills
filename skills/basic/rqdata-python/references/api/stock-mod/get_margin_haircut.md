# get_margin_haircut

<a id="rqdata-API-get_margin_haircut"></a>
<a id="rqdata-API-get_margin_haircut-params"></a>
<a id="rqdata-API-get_margin_haircut-return"></a>
<a id="rqdata-API-get_margin_haircut-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/stock_status.py` 中的 `get_margin_haircut`（第 621 行）。

```python
get_margin_haircut(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取可充抵保证金证券及折算率数据

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码。传入单只或多支股票的 order_book_id

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

起始日期，默认返回最近三个月数据

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，默认返回最近三个月数据

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 (order_book_id, date)。
索引项说明：order_book_id（str, 合约代码）；date（pandas.Timestamp, 日期）。
包含以下数据列：

- haircut_rate : float, 折扣率

- advance_rate : float, 折算率

## 示例

获取 000001.XSHE 的可充抵保证金证券及折算率数据

```pycon
>>> rqdatac.get_margin_haircut('000001.XSHE', 20120830, 20120905)
                          advance_rate  haircut_rate
order_book_id date
000001.XSHE   2012-08-30          0.65          0.35
              2012-08-31          0.65          0.35
              2012-09-03          0.65          0.35
              2012-09-04          0.65          0.35
              2012-09-05          0.65          0.35
```
