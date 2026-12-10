# get_factor_covariance

<a id="rqdata-API-get_factor_covariance"></a>
<a id="rqdata-API-get_factor_covariance-params"></a>
<a id="rqdata-API-get_factor_covariance-return"></a>
<a id="rqdata-API-get_factor_covariance-example"></a>

模块：风险因子 API。来源：`rqdatac/services/factor.py` 中的 `get_factor_covariance`（第 1131 行）。

```python
get_factor_covariance(date, horizon='daily', model='v1', industry_mapping='sws_2021')
```

获取因子协方差矩阵

## 参数

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

参考日期（例如： '2017-03-03'）

**`horizon`** — `str, optional`

预测期限。默认为 'daily'，可选 'monthly' 或 'quarterly'

**`model`** — `str, optional`

'v1'、'v2'、'v2trd'、'v3' 或 'v3trd' 模型版本。

**`industry_mapping`** — `str, optional`

'sws_2021' - 申万 2021 行业分类
'citics_2019' - 中信 2019 行业分类
默认：industry_mapping = 'sws_2021'

## 返回

pandas.DataFrame
方差-协方差矩阵的 DataFrame，index 和 columns 均为因子名称。

## 示例

```pycon
>>> rqdatac.get_factor_covariance('20170303', horizon='daily')
```

beta  book_to_price  comovement  earnings_yield    growth  ...
factor
beta                 0.001163  -2.385022e-04    0.002044   -6.211431e-05 -0.000042  ...
book_to_price       -0.000239   2.517092e-03   -0.000964   -1.118821e-04  0.000054  ...
comovement           0.002044  -9.643928e-04    0.016008   -1.260676e-04 -0.000253  ...
earnings_yield      -0.000062  -1.118821e-04   -0.000126    5.460846e-04 -0.000049  ...

```pycon
>>> rqdatac.get_factor_covariance('20170303', horizon='daily', industry_mapping='citics_2019')
```
