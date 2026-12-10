# get_abnormal_stocks_detail

<a id="rqdata-API-get_abnormal_stocks_detail"></a>
<a id="rqdata-API-get_abnormal_stocks_detail-params"></a>
<a id="rqdata-API-get_abnormal_stocks_detail-return"></a>
<a id="rqdata-API-get_abnormal_stocks_detail-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/market_data.py` 中的 `get_abnormal_stocks_detail`（第 1006 行）。

```python
get_abnormal_stocks_detail(order_book_ids, start_date=None, end_date=None, sides=None, types=None, market='cn')
```

获取龙虎榜机构交易明细数据

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，默认为去年当日

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，默认为去年当日

**`sides`** — `str, optional`

买卖方向，
'buy'：买；
'sell'：卖；
'cum'：严重异常期间的累计数据。注意这里并不是指买卖方向的数据总和。
默认返回全部

**`types`** — `str, optional`

异动类型。具体类型及描述见异动类型代码及其对应原因
默认返回全部

**`market`** — `str, optional`

默认是中国市场('cn')，目前仅支持中国市场

## 返回

pandas.DataFrame
索引为 (order_book_id, date)。
索引项说明：order_book_id（str, 合约代码）；date（pandas.Timestamp, 日期）。
包含以下数据列：

- rank : int, 排名

- side : str, 买卖方向

- agency : str, 营业部名称

- buy_value : float, 买入金额

- sell_value : float, 卖出金额

- reason : str, 异动类型名称，即上榜原因

## 示例

获取某一天的龙虎榜机构交易明细数据

```pycon
>>> rqdatac.get_abnormal_stocks_detail('000037.XSHE',20240606,20240606)
                          side  rank                   agency    buy_value  sell_value type     reason
order_book_id date
000037.XSHE   2024-06-06   buy     1   国泰君安证券股份有限公司宜昌珍珠路证券营业部  19984430.00    145680.0  U01  日涨幅偏离值达7%
              2024-06-06   buy     2          中泰证券股份有限公司湖北分公司  15909115.00         0.0  U01  日涨幅偏离值达7%
```
