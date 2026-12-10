# consensus.get_indicator

<a id="rqdata-API-consensus-get_indicator"></a>
<a id="rqdata-API-consensus-get_indicator-params"></a>
<a id="rqdata-API-consensus-get_indicator-return"></a>
<a id="rqdata-API-consensus-get_indicator-example"></a>

模块：一致预期、新闻与 ESG。来源：`rqdatac/services/consensus.py` 中的 `get_indicator`（第 129 行）。

相关资料：[一致预期指标字段](../../factors/consensus-fields.md)

```python
consensus.get_indicator(order_book_ids, fiscal_year, fields=None, start_date=None, end_date=None, date_rule=None, market='cn')
```

获取个股盈利预测综合指标

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id 或 order_book_id 列表

**`fiscal_year`** — `str`

查询年份

**`fields`** — `str | list[str], optional`

字段名称，默认返回全部字段

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

传入日期，默认为 None，不生效；有值传入返回 date 在这区间的数据

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

传入日期，默认为 None，不生效；有值传入返回 date 在这区间的数据

**`date_rule`** — `str, optional`

日期截取规则，和 start_date/end_date 一起使用；传入 'RPT_DT'、'create_tm' 或 'rice_create_tm'

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 (order_book_id, date)。
包含以下数据列：

- institute : str, 研究机构名称

- fiscal_year : str, 查询年份

- rice_create_tm : pandas.Timestamp, 米筐入库时间

- create_tm : pandas.Timestamp, 数据商入库时间

指标字段中 t 代表研报基准年份+1；详情见独立的一致预期字段目录

## 示例

指定查询年份，查询该年的个股盈利预测综合指标

```pycon
>>> rqdatac.consensus.get_indicator('000002.XSHE', fiscal_year='2021',fields=['net_profit_t1','summary'])
```

institute  fiscal_year                         report_title       author  data_source      rice_create_tm           create_tm  net_profit_t  ...
000002.XSHE 2021-...  ...
...
