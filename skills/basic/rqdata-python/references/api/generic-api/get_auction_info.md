# get_auction_info

<a id="rqdata-API-get_auction_info"></a>
<a id="rqdata-API-get_auction_info-params"></a>
<a id="rqdata-API-get_auction_info-return"></a>
<a id="rqdata-API-get_auction_info-example"></a>

模块：通用行情、资产与交易日历。来源：`rqdatac/services/ksh_auction_info.py` 中的 `get_auction_info`（第 139 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
get_auction_info(order_book_ids, start_date=None, end_date=None, frequency='1d', fields=None, market='cn')
```

获取科创板、创业板等股票合约盘后固定价格交易信息，可获取历史和实时

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可输入 order_book_id, order_book_id list，获取 tick 数据时，只支持单个合约

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`frequency`** — `str, optional`

数据的频率。 现在支持日/分钟/tick 级别的数据，默认为'1d'。只支持'1d','1m','tick',不支持'5d'等频率

**`fields`** — `str | list[str], optional`

字段名称

**`market`** — `str, optional`

默认是中国市场('cn')

## 返回

pandas.DataFrame
包含盘后数据的 DataFrame

- close : float, 收盘价

- volume : float, 成交量

- total_turnover : float, 成交额

- bid_vol : nt, 申买入量(tick 数据专用)

- ask_vol : int, 申卖出量(tick 数据专用)

## 示例

获取合约列表盘后日线数据

```pycon
>>> get_auction_info(['688012.XSHG','688011.XSHG'],'20190722','20190722','1d')
                       close volume total_turnover
order_book_id date
688012.XSHG 2019-07-22 81.03 112858.0 9144883.74
688011.XSHG 2019-07-22 70.17 19350.0 1357789.50
```

获取单一合约盘后分钟数据

```pycon
>>> get_auction_info('688012.XSHG','20190722','20190722','1m')
                   close volume total_turnover
order_book_id datetime
688012.XSHG 2019-07-22 15:06:00 81.03 1400.0 113442.00
            2019-07-22 15:07:00 81.03 600.0 48618.00
...
            2019-07-22 15:29:00 81.03 3241.0 262618.23
            2019-07-22 15:30:00 81.03 1400.0 113442.00
```
