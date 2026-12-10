# consensus.get_comp_indicators

<a id="rqdata-API-get_consensus_comp_indicators"></a>
<a id="rqdata-API-get_consensus_comp_indicators-params"></a>
<a id="rqdata-API-get_consensus_comp_indicators-return"></a>
<a id="rqdata-API-get_consensus_comp_indicators-example"></a>

模块：一致预期、新闻与 ESG。来源：`rqdatac/services/consensus.py` 中的 `get_comp_indicators`（第 408 行）。

相关资料：[一致预期指标字段](../../factors/consensus-fields.md)

```python
consensus.get_comp_indicators(order_book_ids, start_date=None, end_date=None, fields=None, report_range=0, market='cn')
```

获取个股一致预期数据

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id 或 order_book_id 列表

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

传入日期，默认为当天

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

传入日期，默认为当天

**`fields`** — `str | list[str], optional`

字段名称，默认返回全部字段

**`report_range`** — `int, optional`

研报范围
0-不考虑补录入&包括所有报告数据（历史值修复会存在数值变动，需要不变的话传入 3）
1-考虑补录入&包括所有报告数据
2-考虑补录入&仅包括公司报告数据
3-不考虑补录入&包括所有报告数据
4-不考虑补录入&仅包括公司报告数据

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 (order_book_id, date)。
索引项说明：order_book_id（str, 合约代码）；date（pandas.Timestamp, 发布日期, 每个交易日都会有数据）。
包含以下数据列：

- report_year_t : str, 最近年报的年度

- rice_create_tm : pandas.Timestamp, 米筐入库时间

- create_tm : pandas.Timestamp, 数据商入库时间

- report_range : int, 研报范围（0/1/2/3/4）

指标字段中 t 代表最近一期年报；report_range=0 与 report_range=1、2、3、4 的可选字段分别见独立的一致预期字段目录

## 示例

获取一个股票在 2021-03-01~2021-04-01 的数据

```pycon
>>> rqdatac.consensus.get_comp_indicators('600000.XSHG','2021-03-01','2021-04-01',fields=['comp_con_eps_t1','comp_con_eps_ftm','ty_eps_t2'])
```

report_year_t comp_con_eps_t1 comp_con_eps_ftm ty_eps_t2
order_book_id date
600000.XSHG   2021-03-01           2019          1.9871           2.1152    2.0649
600000.XSHG   2021-03-02           2019          1.9871           2.1152    2.0648
...
