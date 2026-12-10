# consensus.get_industry_rating

<a id="rqdata-API-get_consensus_industry_rating"></a>
<a id="rqdata-API-get_consensus_industry_rating-params"></a>
<a id="rqdata-API-get_consensus_industry_rating-return"></a>
<a id="rqdata-API-get_consensus_industry_rating-example"></a>

模块：一致预期、新闻与 ESG。来源：`rqdatac/services/consensus.py` 中的 `get_industry_rating`（第 531 行）。

```python
consensus.get_industry_rating(industries, start_date, end_date, market='cn')
```

获取行业评级数据

## 参数

**`industries`** — `str | list[str]`

行业code是今日投资行业分类代码, 可通过all_consensus_industries()获取全部

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

起始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

结束日期

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 (industry_name, info_date)。
包含以下数据列：

- grade_coef : int, 评级系数

- grade_period : str, 评级时段

- institute : str, 研究机构

- rice_create_tm : pandas.Timestamp, 米筐入库时间

- create_tm : pandas.Timestamp, 数据商入库时间

## 示例

获取酒店、度假村与豪华游轮行业一致预期数据

```pycon
>>> rqdatac.consensus.get_industry_rating(industries='25301020',start_date='2022-01-01',end_date='2022-03-01')
```

industry_code grade_coef grade_period institute
industry_name         info_date
酒店、度假村与豪华游轮 2022-02-18 25301020 2 1 信达证券
                      2022-02-25 25301020 1 1 东莞证券
                      2022-02-16 25301020 2 1 国泰君安
                      2022-01-20 25301020 2 1 信达证券
                      2022-01-23 25301020 2 1 财通证券
                      2022-02-14 25301020 2 1 民生证券
                      2022-01-04 25301020 2 1 东兴证券
                      2022-01-04 25301020 2 1 民生证券
                      2022-01-30 25301020 2 1 国泰君安
                      2022-01-16 25301020 2 1 财通证券
                      2022-01-24 25301020 2 1 民生证券
                      2022-01-29 25301020 2 1 财通证券
                      2022-02-27 25301020 3 1 西南证券
                      2022-02-27 25301020 1 1 国金证券
                      2022-01-07 25301020 4 1 国泰君安
                      2022-02-12 25301020 1 1 国金证券
...
