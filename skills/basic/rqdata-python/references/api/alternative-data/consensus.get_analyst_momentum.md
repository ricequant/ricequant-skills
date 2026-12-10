# consensus.get_analyst_momentum

<a id="rqdata-API-get_analyst_momentum"></a>
<a id="rqdata-API-get_analyst_momentum-params"></a>
<a id="rqdata-API-get_analyst_momentum-return"></a>
<a id="rqdata-API-get_analyst_momentum-example"></a>

模块：一致预期、新闻与 ESG。来源：`rqdatac/services/consensus.py` 中的 `get_analyst_momentum`（第 1339 行）。

相关资料：[一致预期指标字段](../../factors/consensus-fields.md)

```python
consensus.get_analyst_momentum(order_book_ids, fiscal_year=None, start_date=None, end_date=None, fields=None, report_periods=None, report_range=None, market='cn')
```

获取一致预期分析师动能数据

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id 或 order_book_id 列表

**`fiscal_year`** — `str, optional`

预测年份，默认返回全部

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

起始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`fields`** — `str | list[str], optional`

数据字段，默认返回全部

**`report_periods`** — `str | list[str], optional`

预测时段，默认返回全部
q1 一季度
q2 半年度
q3 三季度
q4 年度

**`report_range`** — `int, optional`

研报范围，默认返回全部
1 考虑补录入&包括所有报告数据
3 不考虑补录入&包括所有报告数据

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 (order_book_id, date)。
包含以下数据列：

- fiscal_year : str, 预测年份

- report_period : str, 预测时段

- report_range : str, 研报范围

可选动能指标的名称、类型和释义参见独立的一致预期字段目录。

## 示例

获取 2024-03-01~2024-03-26 000001.XSHE 的考虑补录入的一致预期分析师动能数据

```pycon
>>> rqdatac.consensus.get_analyst_momentum('000001.XSHE',start_date=20240301,end_date=20240326,report_range=1)
```

fiscal_year report_period  report_range  profit_chg_1w  ...  targ_price_space_sco  grd_em_sco  ana_em_bic_sco  ana_em_non_bic_sco
order_book_id date                                                                ...
000001.XSHE   2024-03-01         2023            q4             1        -0.0170  ...               79.5529     44.3326             NaN             64.0755
              2024-03-01         2024            q4             1         0.0000  ...               78.7097     44.5010             NaN             56.1690
              2024-03-01         2025            q4             1         0.0000  ...               78.9570     44.3938             NaN             65.7358
              2024-03-04         2023            q4             1        -0.0170  ...               84.5650     44.2611             NaN             65.1073
              2024-03-04         2024            q4             1         0.0000  ...               83.7651     44.3416             NaN             58.7515
...
