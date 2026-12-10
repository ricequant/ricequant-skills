# current_performance

<a id="rqdata-API-current_performance"></a>
<a id="rqdata-API-current_performance-params"></a>
<a id="rqdata-API-current_performance-return"></a>
<a id="rqdata-API-current_performance-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/financial.py` 中的 `current_performance`（第 210 行）。

相关资料：[财务指标口径](../../financial-conventions.md)

```python
current_performance(order_book_ids, info_date=None, quarter=None, interval='1q', fields=None, market='cn')
```

查询财务快报数据

默认返回给定的 order_book_id 当前最近一期的快报数据。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码。

**`info_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

公告日期。如果不填(info_date 和 quarter 都为空)，则返回当前日期的最新发布的快报。如果填写，则从 info_date 当天或者之前最新的报告开始抓取。

**`quarter`** — `str, optional`

info_date 参数优先级高于 quarter。如果 info_date 填写了日期，则不查看 quarter 这个字段。 如果 info_date 没有填写而 quarter 有填写，则财报回溯查询的起始报告期，例如'2015q2', '2015q4'分别代表 2015 年半年报以及年报。默认只获取当前报告期财务信息

**`interval`** — `str, optional`

查询财务数据的间隔。例如，填写'5y'，则代表从报告期开始回溯 5 年，每年为相同报告期数据；'3q'则代表从报告期开始向前回溯 3 个季度。不填写默认抓取一期。

**`fields`** — `str | list[str], optional`

抓取对应有效字段返回。默认返回所有字段。具体快报字段见下方。

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame

## 示例

获取单只股票过去一个报告期的快报数据

```pycon
>>> current_performance('000004.XSHE')
      end_date  info_date  operating_revenue    gross_profit    operating_profit    total_profit    np_parent_owners    net_profit_cut    net_operate_cashflow...roe_cut_weighted_yoy    net_operate_cash_flow_per_share_yoy    net_asset_psto_opening
0   2017-12-31  2018-04-14    1.386058e+08           NaN             8796946.37       9716431.21      8566720.65         NaN                NaN                    NaN                                NaN                               NaN
```

获取单只股票多个报告期的总利润

```pycon
>>> current_performance('000004.XSHE',quarter='2017q4',fields='total_profit',interval='2q')
  end_date  info_date  total_profit
0  2017-12-31  2018-04-14  9716431.21
1  2015-12-31  2016-04-15  10808606.48
```
