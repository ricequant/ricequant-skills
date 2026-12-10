# get_holder_number

<a id="rqdata-API-get_holder_number"></a>
<a id="rqdata-API-get_holder_number-params"></a>
<a id="rqdata-API-get_holder_number-return"></a>
<a id="rqdata-API-get_holder_number-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/stock_status.py` 中的 `get_holder_number`（第 1303 行）。

```python
get_holder_number(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取股东户数数据

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，给出单个或多个 order_book_id

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，默认为去年当日

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，默认为去年当日

**`market`** — `str, optional`

默认是中国市场('cn')，目前仅支持中国市场

## 返回

pandas.DataFrame
包含以下字段：

- order_book_ids : str, 合约代码

- info_date : pandas.Timestamp, 发布日期

- end_date : pandas.Timestamp, 截止日期

- share_holders : float, 股东总户数(户)

- avg_share_holders : float, 户均持股数(股/户)

- a_share_holders : float, A 股股东户数(户)

- avg_a_share_holders : float, A 股股东户均持股数(股/户)

- avg_circulation_share_holders : float, 无限售 A 股股东户均持股数(股/户)

- rice_create_tm : pandas.Timestamp, 米筐入库时间

## 示例

获取一个合约最近一年的股东户数数据

```pycon
>>> rqdatac.get_holder_number('000001.XSHE')
                           end_date  share_holders  a_share_holders  avg_circulation_share_holders  avg_share_holders  avg_a_share_holders
order_book_id info_date
000001.XSHE   2023-03-09 2022-12-31       487200.0         487200.0                        39830.0           39831.52             39831.52
              2023-03-09 2023-02-28       477304.0         477304.0                        40656.0           40657.36             40657.36
```
