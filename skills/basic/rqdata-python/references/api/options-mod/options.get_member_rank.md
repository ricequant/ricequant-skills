# options.get_member_rank

<a id="rqdata-API-options-get_member_rank"></a>
<a id="rqdata-API-options-get_member_rank-params"></a>
<a id="rqdata-API-options-get_member_rank-return"></a>
<a id="test-tip"></a>
<a id="rqdata-API-options-get_member_rank-example"></a>

模块：期权。来源：`rqdatac/services/options.py` 中的 `get_member_rank`（第 673 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [期权口径](../../options-conventions.md)

```python
options.get_member_rank(order_book_ids, start_date=None, end_date=None, rank_type=None, option_type=None, market='cn')
```

获取期权持仓排名
中金所及商品交易所支持的排名方式为成交量volume/持买单量long/持卖单量short
上交所深交所支持的排名方式为成交量volume/持仓量position

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码 可传如 'SR' 'SR1709' 'IO2005'等

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`rank_type`** — `str, optional`

排名方式，默认返回全部
volume - 交易量排名
long - 持买仓量排名
short - 持卖仓量排名
position - 持仓量排名

**`option_type`** — `str, optional`

期权类型，默认返回全部
中金所接口不支持该参数，默认为None
call - 看涨/认购/买权
put - 看跌/认沽/卖权

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pandas.DataFrame
返回以 (order_book_id, trading_date, rank_type) 为索引的 DataFrame，包含以下数据列：

- member_name : str, 交易商名称

- rank : int, 排名

- volume : int, 交易量或持仓量（手）

- volume_change : int, 交易量或持仓量的变化（手） 上交所深交所默认返回NaN

- option_type : str, 期权类型 中金所默认返回NaN

## 示例

查询 AP2610 20260626 rank_type=volume option_type=call 期权持仓排名

```pycon
>>> options.get_member_rank('AP2610', 20260626, 20260626, rank_type='volume', option_type='call')
                                      rank option_type member_name  volume  volume_change
order_book_id trading_date rank_type
AP2610        2026-06-26   volume        1        call        海通期货    8636           7203
                           volume        2        call        创元期货    4278           4239
                           volume        3        call        中信建投    4188           3730
                           volume        4        call        光大期货    4029           3368
                           volume        5        call        浙商期货    3869           3336
                           volume        6        call        中信期货    3379           3050
                           volume        7        call        申银万国    2579           1827
                           volume        8        call        国泰君安    2065           1718
                           volume        9        call        华闻期货    1863           1739
                           volume       10        call        五矿期货    1569           1370
                           volume       11        call        华泰期货    1527            916
                           volume       12        call        徽商期货    1124            827
                           volume       13        call        华安期货     798            613
                           volume       14        call        银河期货     702            620
                           volume       15        call        东吴期货     620            597
                           volume       16        call        东方财富     587            353
                           volume       17        call        东证期货     544            390
                           volume       18        call        东航期货     494            430
                           volume       19        call        国贸期货     484            396
                           volume       20        call        平安期货     418            276
```
