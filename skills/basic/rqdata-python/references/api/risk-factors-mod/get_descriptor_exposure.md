# get_descriptor_exposure

<a id="rqdata-API-get_descriptor_exposure"></a>
<a id="rqdata-API-get_descriptor_exposure-params"></a>
<a id="rqdata-API-get_descriptor_exposure-return"></a>
<a id="rqdata-API-get_descriptor_exposure-example"></a>

模块：风险因子 API。来源：`rqdatac/services/factor.py` 中的 `get_descriptor_exposure`（第 919 行）。

```python
get_descriptor_exposure(order_book_ids, start_date, end_date, descriptors=None, model='v1', industry_mapping='sws_2021', use_early_result=False, market='cn')
```

获取一组股票的细分风格因子暴露度

## 参数

**`order_book_ids`** — `str | list[str]`

证券代码（例如： '600705.XSHG'），可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

开始日期（例如： '2017-03-03'）

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

结束日期（例如： '2017-03-20'）

**`descriptors`** — `None | list[str], optional`

细分风格因子。默认获取全部细分风格因子的暴露度（ None）。 细分风格因子字段名称见下方

**`model`** — `str, optional`

'v1' 米筐老风险模型（CNE5）
'v2' 米筐新风险模型（CNLT）
'v2trd' 米筐新风险模型交易模型（CNTR）
'v3' RQDEX 风险模型
'v3trd' RQDEX 交易模型

**`industry_mapping`** — `str, optional`

'sws_2021' - 申万 2021 行业分类
'citics_2019' - 中信 2019 行业分类
默认：industry_mapping = 'sws_2021'。

**`use_early_result`** — `bool, optional`

是否使用节假日第一天临时计算的因子暴露度数据, 若为True, 当没有常规结果时, 将会获取临时计算结果

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
MultiIndex 的 pandas.DataFrame
index 第一个 level 为 order_book_id，第二个 level 为 date， column 为细分风格因子字段名称。

## 示例

获取一只股票的全部细分因子暴露度

```pycon
>>> rqdatac.get_descriptor_exposure('600705.XSHG','20170302','20170307',descriptors=None)
```

book_leverage  cash_earnings_to_price_ratio  ...  three_months_share_turnover  twelve_months_share_turnover
order_book_id date                                                     ...
600705.XSHG   2017-03-02       1.716070                     -2.174376  ...                    -0.572241                      0.073076
600705.XSHG   2017-03-03       1.718035                     -2.161017  ...                    -0.628732                      0.065085
600705.XSHG   2017-03-06       1.719792                     -2.166595  ...                    -0.681997                      0.063982
600705.XSHG   2017-03-07       1.716341                     -2.167661  ...                    -0.685791                      0.071536

获取一只股票一组细分风格因子暴露度

```pycon
>>> rqdatac.get_descriptor_exposure('600705.XSHG','20170302','20170307',descriptors=['earnings_growth','cash_earnings_to_price_ratio','sales_growth'])
```

cash_earnings_to_price_ratio  earnings_growth  sales_growth
order_book_id date
600705.XSHG   2017-03-02                     -2.174376        -0.412443     -0.434541
600705.XSHG   2017-03-03                     -2.161017        -0.412443     -0.434541
600705.XSHG   2017-03-06                     -2.166595        -0.412443     -0.434541
600705.XSHG   2017-03-07                     -2.167661        -0.438942     -0.454265
