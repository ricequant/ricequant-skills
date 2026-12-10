# get_stock_beta

<a id="rqdata-API-get_stock_beta"></a>
<a id="rqdata-API-get_stock_beta-params"></a>
<a id="rqdata-API-get_stock_beta-return"></a>
<a id="rqdata-API-get_stock_beta-example"></a>

模块：风险因子 API。来源：`rqdatac/services/factor.py` 中的 `get_stock_beta`（第 1029 行）。

```python
get_stock_beta(order_book_ids, start_date, end_date, benchmark='000300.XSHG', model='v1', industry_mapping='sws_2021', market='cn')
```

获取个股相对于某个基准的贝塔

## 参数

**`order_book_ids`** — `str | list[str]`

证券代码（例如： '600705.XSHG'），可传入 order_book_id 或 order_book_id 列表

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

开始日期（例如： '2017-03-03'）

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

结束日期（例如： '2017-03-20'）

**`benchmark`** — `str, optional`

基准指数。默认为沪深300（'000300.XSHG'），可选上证50（'000016.XSHG'）、中证500（'000905.XSHG'）、中证800（'000906.XSHG'）以及中证全指（'000985.XSHG'）。

**`model`** — `str, optional`

'v1'、'v2'、'v2trd'、'v3' 或 'v3trd' 模型版本。

**`industry_mapping`** — `str, optional`

'sws_2021' - 申万 2021 行业分类
'citics_2019' - 中信 2019 行业分类
默认：industry_mapping = 'sws_2021'.

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
index 为日期， column 为个股的 order_book_id

## 示例

获取一只股票的基准贝塔值

```pycon
>>> rqdatac.get_stock_beta('600705.XSHG','20170302','20170307')
```

order_book_id  600705.XSHG
date
2017-03-02        1.396796
2017-03-03        1.395106
2017-03-06        1.378063
2017-03-07        1.399051
