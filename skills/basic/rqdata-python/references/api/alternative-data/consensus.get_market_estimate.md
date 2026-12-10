# consensus.get_market_estimate

<a id="rqdata-API-get_consensus_market_estimate"></a>
<a id="rqdata-API-get_consensus_market_estimate-params"></a>
<a id="rqdata-API-get_consensus_market_estimate-return"></a>
<a id="rqdata-API-get_consensus_market_estimate-example"></a>

模块：一致预期、新闻与 ESG。来源：`rqdatac/services/consensus.py` 中的 `get_market_estimate`（第 598 行）。

```python
consensus.get_market_estimate(indexes, fiscal_year, market='cn')
```

获取今日投资的机构预测大势表

## 参数

**`indexes`** — `str | list[str]`

指数列表

**`fiscal_year`** — `str | list[str]`

查询年份，目前仅支持 2017、2018、2019、2020、2021、2022

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 (order_book_id, info_date)。
包含以下数据列：

- fiscal_year : str, 预测年份

- institute : str, 研究机构

- start_date : pandas.Timestamp, 预测开始时间

- end_date : pandas.Timestamp, 预测结束时间

- high : float, 预测高点

- low : float, 预测低点

- period : str, 预测时段

- value : str, 预测值

- rice_create_tm : pandas.Timestamp, 米筐入库时间

- create_tm : pandas.Timestamp, 数据商入库时间

## 示例

```pycon
>>> rqdatac.consensus.get_market_estimate('000001.XSHG', 2021)
                            fiscal_year    institute start_date  ...  period  value
order_book_id info_date                        ...
000001.XSHG   2020-10-13        2021    财信证券 2021-01-01  ...  策略年度报告     中性
              2020-10-16        2021    华融证券 2021-01-01  ...  策略年度报告     中性
              2020-10-23        2021    东北证券 2021-01-01  ...  策略年度报告     中性
              2020-11-01        2021    方正证券 2021-01-01  ...  策略年度报告     中性
              2020-11-02        2021    西南证券 2021-01-01  ...  策略年度报告     中性
                                ...      ...      ...       ...     ...        ...
              2021-12-31        2021    山西证券 2022-01-01  ...  策略月度报告     中性
              2021-12-31        2021    方正证券 2021-12-31  ...   策略日报等     中性
              2021-12-31      2021    东亚前海证券 2022-01-01  ...  策略月度报告     中性
              2021-12-31        2021    粤开证券 2022-01-01  ...  策略月度报告     乐观
              2021-12-31        2021    渤海证券 2022-01-01  ...  策略月度报告     中性
...
```
