# get_specific_return

<a id="rqdata-API-get_specific_return"></a>
<a id="rqdata-API-get_specific_return-params"></a>
<a id="rqdata-API-get_specific_return-return"></a>
<a id="rqdata-API-get_specific_return-example"></a>

模块：风险因子 API。来源：`rqdatac/services/factor.py` 中的 `get_specific_return`（第 1190 行）。

```python
get_specific_return(order_book_ids, start_date, end_date, model='v1', industry_mapping='sws_2021')
```

获取个股特异收益率

## 参数

**`order_book_ids`** — `str | list[str]`

证券代码（例如： '600705.XSHG'），可传入 order_book_id 或 order_book_id 列表

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

开始日期（例如： '2017-03-03'）

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

结束日期（例如： '2017-03-20'）

**`model`** — `str, optional`

'v1'、'v2'、'v2trd'、'v3' 或 'v3trd' 模型版本。

**`industry_mapping`** — `str, optional`

'sws_2021' - 申万 2021 行业分类
'citics_2019' - 中信 2019 行业分类
默认：industry_mapping = 'sws_2021'.

## 返回

pandas.DataFrame
index 为日期， column 为个股的 order_book_id

## 示例

获取一只股票的特异收益率

```pycon
>>> rqdatac.get_specific_return('600705.XSHG','20170302','20170307')
```

order_book_id  600705.XSHG
date
2017-03-02       -0.012205
2017-03-03        0.004288
2017-03-06       -0.005601
2017-03-07        0.022702

获取一组股票的特异收益率

```pycon
>>> rqdatac.get_specific_return(['600705.XSHG','600100.XSHG'],'20170302','20170307')
```

order_book_id  600100.XSHG  600705.XSHG
date
2017-03-02        0.000004    -0.012205
2017-03-03       -0.004658     0.004288
2017-03-06       -0.003140    -0.005601
2017-03-07        0.013050     0.022702
