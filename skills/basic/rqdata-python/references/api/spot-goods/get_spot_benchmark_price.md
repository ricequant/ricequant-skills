# get_spot_benchmark_price

<a id="rqdata-API-get_spot_benchmark_price"></a>
<a id="spot-API-get_spot_benchmark_price-params"></a>
<a id="spot-API-get_spot_benchmark_price-return"></a>
<a id="spot-API-get_spot_benchmark_price-example"></a>

模块：现货。来源：`rqdatac/services/basic.py` 中的 `get_spot_benchmark_price`（第 2795 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
get_spot_benchmark_price(order_book_ids, start_date=None, end_date=None)
```

获取上海黄金交易所基准价数据: 有早盘价和午盘价

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可输入 order_book_id, order_book_id list。比如 'AU9999.SGEX'或者'AG9999.SGEX'

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，默认为近 3 个月

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，默认为近 3 个月

## 返回

pandas.DataFrame
索引为 (order_book_id, date)。
包含以下数据列：

- morning : float, 早盘价格

- noon : float, 午盘价格

## 示例

获取黄金一段时间的早午盘价格。

```pycon
>>> rqdatac.get_spot_benchmark_price('AU9999.SGEX',20230501,20230508)
```

morning    noon
order_book_id date
AU9999.SGEX   2023-05-04   453.77  453.24
              2023-05-05   455.84  455.57
