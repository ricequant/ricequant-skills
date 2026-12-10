# get_status_change_reason

<a id="rqdata-API-get_status_change_reason"></a>
<a id="rqdata-API-get_status_change_reason-params"></a>
<a id="rqdata-API-get_status_change_reason-return"></a>
<a id="rqdata-API-get_status_change_reason-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/stock_status.py` 中的 `get_status_change_reason`（第 1584 行）。

```python
get_status_change_reason(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取股票状态变动原因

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
索引为 (order_book_id, change_date)。
索引项说明：order_book_id（str, 合约代码）；change_date（pandas.TimeStamp, 变动日期）。
包含以下数据列：

- change_type : str, 变动类型，包括暂停上市、终止上市、摘牌、退市整理期

- change_reason: str, 变动原因

- rice_create_tm : pandas.Timestamp, 米筐入库时间

## 示例

获取 000004.XSHE 股票状态变动原因

```pycon
>>> rqdatac.get_status_change_reason('000004.XSHE')
                            change_type change_reason
order_book_id change_date
000004.XSHE 2026-06-23 退市整理期 公司股票进入退市整理期的起始日为2026年6月23日,退市整理期为十五个交易日,预计最后交易...
            2026-07-14 终止上市   根据本所《股票上市规则(2026 年修订)》第9.3.15条的规定以及本所上市审核委员会的审...
```
