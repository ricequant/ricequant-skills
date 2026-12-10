# get_ex_factor

<a id="rqdata-API-get_ex_factor_hk"></a>
<a id="rqdata-API-get_ex_factor_hk-param"></a>
<a id="rqdata-API-get_ex_factor_hk-return"></a>
<a id="rqdata-API-get_ex_factor_hk-example"></a>

模块：港股。来源：`rqdatac/services/market_data.py` 中的 `get_ex_factor`（第 353 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [财务指标口径](../../financial-conventions.md)

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
get_ex_factor(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取某只股票在一段时间内的复权因子（包含起止日期，以除权除息日为查询基准）。如未指定日期，则默认所有。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可输入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，默认返回全部

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，默认返回全部

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；'hk' - 香港市场

## 返回

pandas.DataFrame
索引为 ex_date。
索引项说明：ex_date（pandas.Timestamp, 除权除息日）。
包含以下数据列：

- ex_factor : float, 复权因子，考虑了分红派息与拆分的影响，为一段时间内的股价调整乘数。

- ex_cum_factor : float, 累计复权因子，X 日所在期复权因子 = 当前最新累计复权因子 / 截至 X 日最新累计复权因子。

- announcement_date : pandas.Timestamp, 股权登记日

- ex_end_date : pandas.Timestamp, 复权因子所在期的截止日期

- rice_create_tm : pandas.Timestamp, 米筐入库时间

## 示例

```pycon
>>> get_ex_factor('000001.XSHE', start_date='2013-01-04', end_date='2017-01-04')
            order_book_id  ex_factor  ex_cum_factor announcement_date      ex_date
2013-06-20   000001.XSHE   1.614263      68.255824        2013-06-19
2014-06-12   000001.XSHE   1.216523      83.034780        2014-06-11
2015-04-13   000001.XSHE   1.210638     100.525060        2015-04-10
2016-06-16   000001.XSHE   1.217847     122.424143        2016-06-15
```

ex_end_date
ex_date
2013-06-20  2014-06-11
2014-06-12  2015-04-12
2015-04-13  2016-06-15
2016-06-16         NaT
