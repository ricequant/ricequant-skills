# get_allotment

<a id="rqdata-API-get-allotment"></a>
<a id="rqdata-API-get_allotment-params"></a>
<a id="rqdata-API-get-allotment-return"></a>
<a id="rqdata-API-get-allotment-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/stock_status.py` 中的 `get_allotment`（第 908 行）。

```python
get_allotment(order_book_ids, start_date=None, end_date=None, fields=None, market='cn')
```

获取股票配股信息

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期, 如'1991-01-01'

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，如'2014-01-04'

**`fields`** — `str | list[str], optional`

字段名称，默认返回全部

**`market`** — `str, optional`

地区代码，如'cn'

## 返回

pandas.DataFrame
索引为 (order_book_id, declaration_announcement_date)。
索引项说明：order_book_id（str, 股票合约代码）；declaration_announcement_date（pandas.Timestamp, 首次信息发布日期）。
包含以下数据列：

- proportion : float, 配股比例(每一股对应的配股比例)

- allotted_proportion : float, 实际配股比例(每一股对应的配股比例)

- allotted_shares : float, 实际配股数量

- allotment_price : float, 每股配股价格

- book_closure_date : pandas.Timestamp, 股权登记日

- ex_right_date : pandas.Timestamp, 除权除息日

- stock_type : str, 配股股票类型

- rice_create_tm : pandas.Timestamp, 米筐入库时间

## 示例

获取 600008.XSHG 的配股信息

```pycon
>>> rqdatac.get_allotment('600008.XSHG')
                                             proportion  allotted_proportion  allotted_shares  allotment_price book_closure_date ex_right_date stock_type
order_book_id declaration_announcement_date
600008.XSHG   2019-05-07                            0.3              0.29112     1.655142e+09             2.29        2020-09-18    2020-09-29    a_share
```
