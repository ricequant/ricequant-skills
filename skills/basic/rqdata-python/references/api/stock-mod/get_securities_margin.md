# get_securities_margin

<a id="rqdata-API-get_securities_margin"></a>
<a id="rqdata-API-get_securities_margin-params"></a>
<a id="rqdata-API-get_securities_margin-return"></a>
<a id="rqdata-API-get_securities_margin-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/stock_status.py` 中的 `get_securities_margin`（第 430 行）。

```python
get_securities_margin(order_book_ids, start_date=None, end_date=None, fields=None, market='cn')
```

获取融资融券信息。包括深证融资融券数据以及上证融资融券数据情况。既包括个股数据，也包括市场整体数据。需要注意，融资融券的开始日期为 2010 年 3 月 31 日;根据交易所的原始数据，上交所个股跟整个市场的输出信息列表不一致，个股没有融券余量金额跟融资融券余额两项, 而深交所个股跟整个市场的输出信息列表一致。

## 参数

**`order_book_ids`** — `str | list[str]`

可输入 order_book_id, order_book_id list。另外，输入'XSHG'或'sh'代表整个上证整体情况；'XSHE'或'sz'代表深证整体情况

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，默认取最近三个月的数据

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，默认为当前有数据的最新日期

**`fields`** — `str | list[str], optional`

默认为所有字段。见下方列表

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame | None
以 (order_book_id, date) 为索引；无数据时返回 None。
包含以下字段：

- margin_balance : float, 融资余额

- buy_on_margin_value : float, 融资买入额

- margin_repayment : float, 融资偿还额

- short_balance : float, 融券余额

- short_balance_quantity : float, 融券余量

- short_sell_quantity : float, 融券卖出量

- short_repayment_quantity : float, 融券偿还量

- total_balance : float, 融资融券余额

## 示例

获取沪深两个市场一段时间内的融资余额

```pycon
>>> get_securities_margin(['XSHE', 'XSHG'],start_date='20160801', end_date='20160802', fields='margin_balance')
                         margin_balance
order_book_id date
XSHE        2016-08-01    383762696120
             2016-08-02    382892321734
XSHG        2016-08-01    476355670754
             2016-08-02    476393053057
```
