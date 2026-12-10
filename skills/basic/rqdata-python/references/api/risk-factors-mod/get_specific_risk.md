# get_specific_risk

<a id="rqdata-API-get_specific_risk"></a>
<a id="rqdata-API-get_specific_risk-params"></a>
<a id="rqdata-API-get_specific_risk-return"></a>
<a id="rqdata-API-get_specific_risk-example"></a>

模块：风险因子 API。来源：`rqdatac/services/factor.py` 中的 `get_specific_risk`（第 1258 行）。

```python
get_specific_risk(order_book_ids, start_date, end_date, horizon='daily', model='v1', industry_mapping='sws_2021')
```

获取一组股票的特异波动率

## 参数

**`order_book_ids`** — `str | list[str]`

证券代码（例如： '600705.XSHG'），可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

开始日期（例如： '2017-03-03'）

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

结束日期（例如： '2017-03-20'）

**`horizon`** — `str, optional`

预测期限。默认为日度（'daily'），可选月度（'monthly'）或季度（'quarterly'）

**`model`** — `str, optional`

'v1'、'v2'、'v2trd'、'v3' 或 'v3trd' 模型版本。

**`industry_mapping`** — `str, optional`

'sws_2021' - 申万 2021 行业分类
'citics_2019' - 中信 2019 行业分类
默认：industry_mapping = 'sws_2021'

## 返回

pandas.DataFrame
index 为日期， column 为个股的 order_book_id

## 示例

获取一只股票的特异波动率

```pycon
>>> rqdatac.get_specific_risk('600705.XSHG','20170303','20170308',horizon='daily')
```

order_book_id  600705.XSHG
date
2017-03-03        0.191777
2017-03-06        0.187424
2017-03-07        0.189880
2017-03-08        0.186224

获取一组股票的特异波动率

```pycon
>>> rqdatac.get_specific_risk(['600705.XSHG','600100.XSHG'],'20170303','20170308',horizon='daily')
```

order_book_id  600100.XSHG  600705.XSHG
date
2017-03-03        0.146083     0.191777
2017-03-06        0.142691     0.187424
2017-03-07        0.142536     0.189880
2017-03-08        0.139857     0.186224
