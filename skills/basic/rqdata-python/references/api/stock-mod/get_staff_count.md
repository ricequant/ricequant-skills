# get_staff_count

<a id="rqdata-API-get_staff_count"></a>
<a id="rqdata-API-get_staff_count-params"></a>
<a id="rqdata-API-get_staff_count-return"></a>
<a id="rqdata-API-get_staff_count-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/stock_status.py` 中的 `get_staff_count`（第 1529 行）。

```python
get_staff_count(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取员工数量数据

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，默认值 None，返回全部数据

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，默认值 None，返回全部数据

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 (order_book_id, info_date)。
索引项说明：order_book_id（str, 合约代码）；info_date（pandas.Timestamp, 发布日期）。
包含以下数据列：

- end_date : pandas.Timestamp, 截止日期

- total_staff : int, 职工总数

- rice_create_tm : pandas.Timestamp, 米筐入库时间

## 示例

获取 000001.XSHE 员工总数

```pycon
>>> rqdatac.get_staff_count('000001.XSHE',start_date = 20240101,end_date = 20250801)
                        end_date staff_count
order_book_id info_date
000001.XSHE 2024-03-15 2023-12-31 43119
            2024-08-16 2024-06-30 40830
```
