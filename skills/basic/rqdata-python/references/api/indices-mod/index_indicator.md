# index_indicator

<a id="rqdata-API-index_indicator"></a>
<a id="rqdata-API-index_indicator-params"></a>
<a id="rqdata-API-index_indicator-return"></a>
<a id="rqdata-API-index_indicator-example"></a>

模块：指数与场内 ETF。来源：`rqdatac/services/index.py` 中的 `index_indicator`（第 279 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
index_indicator(order_book_ids, start_date=None, end_date=None, fields=None, market='cn')
```

获取指数每日估值指标。

目前仅支持部分市值加权指数的市盈率和市净率，支持的市值指数列表可点
https://assets.ricequant.com/vendor/rqdata/market-index-list_20230522.xlsx 下载

## 参数

**`order_book_ids`** — `str | list[str]`

可输入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

结束日期，start_date ,end_date 不传参数时默认返回最近三个月的数据

**`fields`** — `str | list[str], optional`

查询字段

- 'pe_ttm': 市盈率 ttm （对应成分股的市值之和 / 成分股最新一期的滚动归属母公司净利润之和）

- 'pe_lyr': 市盈率 lyr （对应成分股的市值之和 / 成分股最新年报归属母公司净利润之和）

- 'pb_ttm': 市净率 ttm （对应成分股的市值之和 / 成分股最新一期的滚动归属母公司权益之和）

- 'pb_lyr': 市净率 lyr （对应成分股的市值之和 / 成分股最新年报归属母公司权益之和）

- 'pb_lf':  市净率 lf （对应成分股的市值之和 / 成分股最新一期的归属母公司权益之和）

- 'total_market_value': 总市值，成分股的总市值之和

- 'circulation_market_value': 流通市值 成分股流通市值之和

- 'free_circulation_market_value': 自由流通市值 成分股自由流通市值之和

- 'dividend_yield_ttm': 股息率 （成分股权重 * 成分股近12个月每股现金分红总额数据 / 成分股总市值 之和）

**`market`** — `str`

默认是中国市场('cn')，目前仅支持中国市场

## 返回

pandas.DataFrame
包含以下字段：

- 'pe_ttm' : float, 市盈率 ttm （对应成分股的市值之和 / 成分股最新一期的滚动归属母公司净利润之和）

- 'pe_lyr' : float, 市盈率 lyr （对应成分股的市值之和 / 成分股最新年报归属母公司净利润之和）

- 'pb_ttm' : float, 市净率 ttm （对应成分股的市值之和 / 成分股最新一期的滚动归属母公司权益之和）

- 'pb_lyr' : float, 市净率 lyr （对应成分股的市值之和 / 成分股最新年报归属母公司权益之和）

- 'pb_lf' : float,  市净率 lf （对应成分股的市值之和 / 成分股最新一期的归属母公司权益之和）

- 'total_market_value': 总市值，成分股的总市值之和

- 'circulation_market_value': 流通市值 成分股流通市值之和

- 'free_circulation_market_value': 自由流通市值 成分股自由流通市值之和

- 'dividend_yield_ttm': 股息率 （成分股权重 * 成分股近12个月每股现金分红总额数据 / 成分股总市值 之和）

## 示例

```pycon
>>> index_indicator(['000016.XSHG','000300.XSHG'],start_date=20170402,end_date=20170408)
                                pb_lf      pb_lyr     pb_ttm     pe_lyr      pe_ttm
order_book_id   trade_date
000016.XSHG     2017-04-05  1.183987   1.196851   1.225406   10.854710   10.778091
                2017-04-06  1.183772   1.195776   1.225508   10.842157   10.779690
                2017-04-07  1.185690   1.197714   1.227494   10.859727   10.797159
000300.XSHG     2017-04-05  1.503460   1.533702   1.563953   13.899681   13.773018
                2017-04-06  1.505061   1.534583   1.565892   13.904718   13.790629
                2017-04-07  1.508388   1.537986   1.569359   13.935358   13.820774
```
