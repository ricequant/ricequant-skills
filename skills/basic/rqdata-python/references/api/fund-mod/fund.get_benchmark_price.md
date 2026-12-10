# fund.get_benchmark_price

<a id="rqdata-API-fund-get_benchmark_price"></a>
<a id="rqdata-API-fund-get_benchmark_price-params"></a>
<a id="rqdata-API-fund-get_benchmark_price-return"></a>
<a id="rqdata-API-fund-get_benchmark_price-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_benchmark_price`（第 2261 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_benchmark_price(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取基金 benchmark 价格

## 参数

**`order_book_ids`** — `str | list[str]`

基金order_book_id, str or list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，不指定则不限制开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，不指定则不限制结束日期

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 (order_book_id, date)。
包含以下数据列：

- close : float, 收盘价

## 示例

```pycon
>>> fund.get_benchmark_price('1015003',start_date=20200520,end_date=20200526)
                          close
order_book_id date
1015003       2020-05-20  1650.3720
              2020-05-21  1631.6981
...
```
