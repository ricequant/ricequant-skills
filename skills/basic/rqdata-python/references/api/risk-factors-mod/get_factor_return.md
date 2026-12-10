# get_factor_return

<a id="rqdata-API-get_factor_return"></a>
<a id="rqdata-API-get_factor_return-params"></a>
<a id="rqdata-API-get_factor_return-return"></a>
<a id="rqdata-API-get_factor_return-example"></a>

模块：风险因子 API。来源：`rqdatac/services/factor.py` 中的 `get_factor_return`（第 284 行）。

```python
get_factor_return(start_date, end_date, factors=None, universe='whole_market', method='implicit', industry_mapping='sws_2021', model='v1', market='cn')
```

获取因子收益率

## 参数

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

开始日期（例如： '2017-03-03'）

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

结束日期（例如： '2017-03-20'）

**`factors`** — `None | list[str], optional`

因子。默认获取全部因子的因子收益率(None)。
当 method 参数取值为 'implicit'，可返回全部因子（风格、行业、市场联动）的隐式因子收益率；
当 method 参数取值为 'explicit'，只返回风格因子的显式因子收益率。

**`universe`** — `str | list[str], optional`

股票池。默认调用全市场收益率（'whole_market'）。可选沪深300（'000300.XSHG'）、中证500（'000905.XSHG'）、中证800（'000906.XSHG'）。

**`method`** — `str, optional`

计算方法。默认为 'implicit'（隐式因子收益率），可选 'explicit'（显式风格因子收益率）。

**`industry_mapping`** — `str, optional`

'sws_2021' - 申万 2021 行业分类
'citics_2019' - 中信 2019 行业分类
默认：industry_mapping = 'sws_2021'.

**`model`** — `str, optional`

'v1'、'v2'、'v2trd'、'v3' 或 'v3trd' 模型版本。

**`market`** — `str, optional`

地区代码， 现在仅支持 'cn'。

## 返回

pandas.DataFrame
index 为日期， column 为因子字段名称

## 示例

获取全部因子的因子收益率

```pycon
>>> rqdatac.get_factor_return('20170302','20170307',factors=None,universe='whole_market',industry_mapping='sws_2021')
```

factor          beta  book_to_price  comovement  earnings_yield    growth  leverage  liquidity  momentum  non_linear_size  residual_volatility      size      交通运输        传媒      公用事业      农林牧渔      医药生物      商贸零售
date
2017-03-02    ...
