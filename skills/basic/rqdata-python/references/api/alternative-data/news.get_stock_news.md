# news.get_stock_news

<a id="rqdata-API-news_get_stock_news"></a>
<a id="rqdata-API-news_get_stock_news-params"></a>
<a id="rqdata-API-news_get_stock_news-return"></a>
<a id="rqdata-API-news_get_stock_news-example"></a>

模块：一致预期、新闻与 ESG。来源：`rqdatac_news/api.py` 中的 `get_stock_news`（第 54 行）。

Python 使用本接口需安装 `rqdatac_news` 扩展包。CLI 无需安装此 Python 扩展。

```python
news.get_stock_news(order_book_ids, start_date=None, end_date=None, fields=None)
```

获取个股新闻情绪指标

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

查询开始时间，不传入默认返回最近 1 个月的数据

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

查询结束时间，不传入默认返回最近 1 个月的数据

**`fields`** — `str | list[str]`

字段名称，默认返回全部字段

## 返回

pandas.DataFrame
索引为 (order_book_id, datetime), datetime 为新闻对应时间戳
包含以下数据列：

- news_id : int, 新闻 Id

- title : str, 新闻标题

- original_time : pandas.Timestamp, 新闻发布时间

- url : str, 新闻 Url

- source : str, 新闻源

- news_emotion_indicator : int, 新闻舆情指标，其中 -1 代表负向、0 代表中性、1 代表正向

- news_neutral_weight : float, 新闻舆情中性指标权重

- news_positive_weight : float, 新闻舆情正向指标权重

- news_negative_weight : float, 新闻舆情负向指标权重

- company_relevance : float, 公司标签的相关度

- company_emotion_indicator : int, 公司舆情指标，其中 -1 代表负向、0 代表中性、1 代表正向

- company_neutral_weight : float, 公司舆情中性指标权重

- company_positive_weight : float, 公司舆情正向指标权重

- company_negative_weight : float, 公司舆情负向指标权重

## 示例

获取一个股票在 2021-03-01 的新闻舆情数据

```pycon
>>> rqdatac.news.get_stock_news('000001.XSHE','2021-03-01','2021-03-01')
```

order_book_id datetime            news_id    title                                  company_negative_weight
000001.XSHE   2021-03-01 00:15:56 29752958   区域房企在行动 成都之后花样年、德商云南再联手         0.2569
000001.XSHE   2021-03-01 09:17:15 29759908   哈尔滨南岗区5个重点项目集中签约...             0.0197
000001.XSHE   2021-03-01 11:05:18 29766059   似曾相似的震荡回调市场...                       0.0030
...
