# get_turnover_rate

<a id="rqdata-API-get_turnover_rate_hk"></a>
<a id="rqdata-API-get_turnover_rate_hk-params"></a>
<a id="rqdata-API-get_turnover_rate_hk-return"></a>
<a id="rqdata-API-get_turnover_rate_hk-example"></a>

模块：港股。来源：`rqdatac/services/market_data.py` 中的 `get_turnover_rate`（第 428 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
get_turnover_rate(order_book_ids, start_date=None, end_date=None, fields=None, market='cn')
```

获取历史换手率

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可输入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，不传入 start_date ,end_date 则 默认返回最近三个月的数据

**`fields`** — `str | list[str], optional`

默认为所有字段。当天换手率 - `today`，过去一周平均换手率 - `week`，过去一个月平均换手率 - `month`，过去一年平均换手率 - `year`，当年平均换手率 - `current_year`

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；'hk' - 香港市场

## 返回

pandas.DataFrame | None
以 (order_book_id, tradedate) 为索引，列为查询的换手率字段；无数据时返回 None。

## 示例

获取平安银行历史换手率情况

```pycon
>>> get_turnover_rate('000001.XSHE',20160801,20160806)
                        today   week  month   year current_year
order_book_id tradedate
000001.XSHE   2016-08-01 0.5190 0.4033 0.3175 0.5027 0.3585
              2016-08-02 0.3070 0.4243 0.3206 0.5019 0.3581
              2016-08-03 0.2902 0.4104 0.3193 0.5011 0.3576
              2016-08-04 0.9189 0.4703 0.3443 0.5000 0.3615
              2016-08-05 0.4962 0.4984 0.3476 0.4993 0.3624
```

获取平安银行与中信银行一段时间内的周平均换手率

```pycon
>>> get_turnover_rate(['000001.XSHE', '601998.XSHG'], '20160801', '20160812', 'week')
                               week
order_book_id    tradedate
000001.XSHE      2016-08-01    0.4033
                 2016-08-02    0.4243
601998.XSHG      2016-08-01    0.1184
                 2016-08-02    0.1113
```
