# consensus.get_price

<a id="rqdata-API-get_consensus_price"></a>
<a id="rqdata-API-get_consensus_price-params"></a>
<a id="rqdata-API-get_consensus_price-return"></a>
<a id="rqdata-API-get_consensus_price-example"></a>

模块：一致预期、新闻与 ESG。来源：`rqdatac/services/consensus.py` 中的 `get_price`（第 207 行）。

相关资料：[一致预期指标字段](../../factors/consensus-fields.md)

```python
consensus.get_price(order_book_ids, start_date=None, end_date=None, fields=None, adjust_type='none', market='cn')
```

获取个股预测股价数据

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期 （start_date,end_date 不传时，返回最近三个月的数据）

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`fields`** — `str | list[str], optional`

字段名称，默认返回全部字段

**`adjust_type`** — `str, optional`

复权方式，默认为 'none'， 不复权 - 'none'，前复权 - 'pre'，后复权 - 'post'

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 (order_book_id, date)。
索引项说明：order_book_id（list, 合约代码）；date（pandas.Timestamp, 发布日期）。
包含以下数据列：

- institute : str, 研究机构名称

- rice_create_tm : pandas.Timestamp, 米筐入库时间

- create_tm : pandas.Timestamp, 数据商入库时间

指标字段中 t 代表研报发布日期那个时间；部分需要返回的价格字段，详情见独立的一致预期字段目录

## 示例

获取一个股票在 2022-01-01~2022-02-01 的股价预测数据预测净利润(T+1 年)数据

```pycon
>>> rqdatac.consensus.get_price('000001.XSHE',start_date='20220101',end_date='20220201')
                            institute half_year_target_price one_year_target_price quarter_recommendation half_year_recommendation one_year_recommendation
order_book_id date
000001.XSHG 2022-01-02 东北证券     NaN              NaN              1.0                     NaN                         NaN
                2022-01-03 浙商证券     33.03            NaN                 1.0                     NaN                         NaN
                2022-01-03 华泰证券     NaN              NaN                 1.0                     NaN                      NaN
                2022-01-04 华安证券     NaN              NaN                 1.0                  NaN                      NaN
                2022-01-04 广发证券     NaN                 NaN                 1.0                 NaN                         NaN
                ... ... ... ... ... ... ...
                2022-01-24 国泰君安     NaN              NaN              1.0                  NaN                         NaN
                2022-01-25 中泰证券     NaN              NaN              2.0              NaN                         NaN
                2022-01-25 中金公司     NaN              NaN                     2.0                 NaN                         NaN
                2022-01-28 广发证券     NaN              NaN                     1.0                 NaN                         NaN
                2022-01-30 中泰证券     NaN                 NaN              2.0                 NaN                         NaN
...
```
