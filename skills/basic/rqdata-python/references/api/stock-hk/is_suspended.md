# is_suspended

<a id="rqdata-API-is_suspended_hk"></a>
<a id="rqdata-API-is_suspended_hk-params"></a>
<a id="rqdata-API-is_suspended_hk-return"></a>
<a id="rqdata-API-is_suspended_hk-example"></a>

模块：港股。来源：`rqdatac/services/stock_status.py` 中的 `is_suspended`（第 255 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
is_suspended(order_book_ids, start_date=None, end_date=None, market='cn')
```

判断某只股票在一段时间（包含起止日期）是否全天停牌。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码。传入单只或多支股票的 order_book_id

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，默认为股票上市日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，默认为当前日期，如果股票已经退市，则为退市日期

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；'hk' - 香港市场

## 返回

pandas.DataFrame
如果在查询期间内股票尚未上市，或已经退市，则函数返回 None；如果开始日期早于股票上市日期，则以股票上市日期作为开始日期。

## 示例

获取武钢股份从 2016 年 6 月 24 日至今（2016 年 8 月 31 日）的停牌情况：

```pycon
>>> is_suspended('武钢股份', start_date='20160624')
               600005.XSHG
2016-06-24       False
2016-06-27        True
2016-06-28        True
2016-06-29        True
2016-06-30        True
```

```pycon
>>> is_suspended(['武钢股份','000001.XSHE'], start_date='20160624')
   000001.XSHE 600005.XSHG
2016-06-24 False False
2016-06-27 False True
2016-06-28 False True
```
