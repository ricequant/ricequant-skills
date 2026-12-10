# get_factor_exposure

<a id="rqdata-API-get_factor_exposure"></a>
<a id="rqdata-API-get_factor_exposure-params"></a>
<a id="rqdata-API-get_factor_exposure-return"></a>
<a id="rqdata-API-get_factor_exposure-example"></a>

模块：风险因子 API。来源：`rqdatac/services/factor.py` 中的 `get_factor_exposure`（第 424 行）。

```python
get_factor_exposure(order_book_ids, start_date=None, end_date=None, factors=None, industry_mapping='sws_2021', model='v1', use_early_result=False, market='cn')
```

获取一组股票的因子暴露度

## 参数

**`order_book_ids`** — `str | list[str]`

证券代码（例如： '600705.XSHG'），可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期（例如： '2017-03-03'）

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期（例如： '2017-03-20'），不传入 start_date ,end_date 则 默认返回最近三个月的数据

**`factors`** — `None | list[str], optional`

风险因子。默认获取全部风格因子暴露度（ None）。

**`industry_mapping`** — `str, optional`

'sws_2021' - 申万 2021 行业分类
'citics_2019' - 中信 2019 行业分类
默认：industry_mapping = 'sws_2021'。

**`model`** — `str, optional`

'v1' 米筐老风险模型（CNE5）
'v2' 米筐新风险模型（CNLT）
'v2trd' 米筐新风险模型交易模型（CNTR）
'v3' RQDEX 风险模型
'v3trd' RQDEX 交易模型

**`use_early_result`** — `bool, optional`

是否使用节假日第一天临时计算的因子暴露度数据, 若为True, 当没有常规结果时, 将会获取临时计算结果

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
MultiIndex 的 pandas.DataFrame
index 第一个 level 为 order_book_id，第二个 level 为 date， columns 为因子字段名称。

## 示例

获取单一股票的因子暴露度

```pycon
>>> rqdatac.get_factor_exposure('600705.XSHG','20170302','20170307',factors=None,industry_mapping='sws_2021' )
```

date       order_book_id
2017-03-02 600705.XSHG   -0.765684 -0.085280       0.368789        0.285730  -0.145475  1.423206            -0.643894        -0.779187           1  1.519396 -1.712015   0    0   0     0     0     0     0     0   0     0   0     0     0    0   0     0   0     0     0     0   0     0     0     1     0     0     0     0   0     0   0
2017-03-03 600705.XSHG   -0.707014 -0.088001       0.373052        0.290378  -0.171835  1.428292            -0.801934        -0.773588           1  1.521861 -1.711590   0    0   0     0     0     0     0     0   0     0   0     0     0    0   0     0   0     0     0     0   0     0     0     1     0     0     0     0   0     0   0
2017-03-06 600705.XSHG   -0.733606 -0.142462       0.392585        0.310572  -0.199674  1.423293            -0.796411        -0.792342           1  1.523406 -1.711635   0    0   0     0     0     0     0     0   0     0   0     0     0    0   0     0   0     0     0     0   0     0     0     1     0     0     0     0   0     0   0
2017-03-07 600705.XSHG   -0.755761 -0.108790       0.403361        0.076728  -0.159671  1.450870            -0.727523        -0.743816           1  1.593371 -1.300758   0    0   0     0     0     0     0     0   0     0   0     0     0    0   0     0   0     0     0     0   0     0     0     1     0     0     0     0   0     0   0

获取多股票的因子暴露度

```pycon
>>> rqdatac.get_factor_exposure(['600705.XSHG','601600.XSHG'],'20170302','20170307',factors=None,industry_mapping='sws_2021' )
```
