# get_factor

<a id="rqdata-API-get_factor_hk"></a>
<a id="rqdata-API-get_factor_hk-params"></a>
<a id="rqdata-API-get_factor_hk-return"></a>
<a id="rqdata-API-get_factor_hk-example"></a>

模块：港股。来源：`rqdatac/services/factor.py` 中的 `get_factor`（第 105 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [财务指标口径](../../financial-conventions.md) · [宏观与财务因子清单](../../factors/index.md) · [港股因子目录](../../factors/get-factor-hk.md)

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
get_factor(order_book_ids, factor, start_date=None, end_date=None, universe=None, market='cn', **kwargs)
```

获取因子值

默认返回指定因子上一个交易日的值.

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`factor`** — `str | list[str]`

因子名称，可查询 get_all_factor_names() 得到所有有效因子字段

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期。注：如使用开始日期，则必填结束日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期。注：若使用结束日期，则开始日期必填

**`universe`** — `str, optional`

指定因子计算时的股票域，米筐所有公共因子均在全市场范围计算，此参数保留为 None 即可

.. deprecated:: 2

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；'hk' - 香港市场

## 返回

pandas.DataFrame | None
索引为 (order_book_id, date)，数据列为 factor 参数指定的因子名，对应值为各日期的因子值。
无数据时返回 None。单个或多个因子均返回上述多层索引 DataFrame。
因子清单、字段释义和公式参见独立因子资料；可用名称通过 get_all_factor_names(market=market) 查询。

## 示例

获取财务指标因子数据

```pycon
>>> get_factor(['000001.XSHE','000002.XSHE'],'debt_to_equity_ratio',start_date='20180102',end_date='20180103')
                                  debt_to_equity_ratio
order_book_id      date
000002.XSHE        2018-01-02     7.3097
                   2018-01-03     7.3097
000001.XSHE        2018-01-02     13.3848
                   2018-01-03     13.3848
```

获取技术指标因子数据

```pycon
>>> get_factor(['000001.XSHE','600000.XSHG'],['MACD_DIFF','OBOS','AR'],'20200401','20200402')
                               MACD_DIFF    OBOS    AR
order_book_id       date
600000.XSHG 2020-04-01      -0.252972       2.0     86.486486
            2020-04-02      -0.237592       4.0     79.701493
000001.XSHE 2020-04-01      -0.564380       2.0     110.490694
            2020-04-02      -0.530793       4.0     105.396290
```
