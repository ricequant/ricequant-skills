# get_pit_financials_ex

<a id="rqdata-API-get_pit_financials_ex_hk"></a>
<a id="rqdata-API-get_pit_financials_ex_hk-params"></a>
<a id="rqdata-API-get_pit_financials_ex_hk-return"></a>
<a id="rqdata-API-get_pit_financials_ex_hk-example"></a>

模块：港股。来源：`rqdatac/services/financial.py` 中的 `get_pit_financials_ex`（第 99 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [财务指标口径](../../financial-conventions.md) · [宏观与财务因子清单](../../factors/index.md) · [港股 PIT 财务字段](../../factors/pit-financials-hk.md)

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
get_pit_financials_ex(order_book_ids, fields, start_quarter, end_quarter, date=None, statements='latest', market='cn')
```

查询季度财务信息(point-in-time 形式)

以给定一个报告期回溯的方式获取季度基础财务数据（三大表），即利润表，资产负债表，现金流量表。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`fields`** — `list`

需要返回的财务字段。

**`start_quarter`** — `str`

财报回溯查询的起始报告期，例如'2015q2'代表 2015 年半年报 。

**`end_quarter`** — `str`

财报回溯查询的截止报告期，例如'2015q4'代表 2015 年年报。

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询日期，默认查询日期为当前最新日期

**`statements`** — `str, optional`

基于查询日期，返回某一个报告期的所有记录或最新一条记录，设置 statements 为 all 时返回所有记录，statements 等于 latest 时返回最新的一条记录，默认为 latest.

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；'hk' - 香港市场

## 返回

pandas.DataFrame | None
索引为 (order_book_id, quarter)，quarter 为报告期，例如 '2023q2'。
无数据时返回 None。数据列包括 fields 参数指定的财务字段和以下固定信息：

- info_date : pandas.Timestamp, 公告发布日

- if_adjusted : int, 是否为非当期财报数据；0 为当期，1 为非当期，例如后续财报再次披露的历史期间数值。

- rice_create_tm : pandas.Timestamp, 米筐数据入库时间

港股还包含：

- fiscal_year : pandas.Timestamp, 财政年度

- standard : str, 会计准则及公司类型

可查询的利润表、资产负债表和现金流量表字段及中文释义参见独立财务字段目录，
港股字段按会计准则和公司类型分类；fields 应使用对应市场支持的字段。

## 示例

获取股票 2018q2-2018q3 各报告期最新一次记录

```pycon
>>> get_pit_financials_ex(fields=['revenue','net_profit'], start_quarter='2018q2', end_quarter='2018q3',order_book_ids=['000001.XSHE','000048.XSHE'])
                  info_date revenue if_adjusted net_profit
order_book_id quarter
000001.XSHE 2018q2 2019-08-08 5.724100e+10 1 1.337200e+10
            2018q3 2019-10-22 8.666400e+10 1 2.045600e+10
000048.XSHE 2018q2 2019-08-31 7.362684e+08 1 -3.527276e+07
            2018q3 2019-10-31 1.216331e+09 1 -4.566952e+07
```

获取股票 2018q2 所有的记录

```pycon
>>> get_pit_financials_ex(fields=['revenue','net_profit'], start_quarter='2018q2', end_quarter='2018q2',order_book_ids=['000001.XSHE','000048.XSHE'],statements='all')
                  info_date revenue if_adjusted net_profit
order_book_id quarter
000001.XSHE 2018q2 2018-08-16 5.724100e+10 0 1.337200e+10
            2018q2 2019-08-08 5.724100e+10 1 1.337200e+10
000048.XSHE 2018q2 2018-08-31 1.063670e+09 0 7.790205e+07
            2018q2 2018-10-31 1.060487e+09 0 7.880372e+07
            2018q2 2019-06-15 7.362684e+08 0 -3.527276e+07
            2018q2 2019-08-31 7.362684e+08 1 -3.527276e+07
```
