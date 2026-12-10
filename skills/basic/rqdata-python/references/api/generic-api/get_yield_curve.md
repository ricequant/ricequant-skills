# get_yield_curve

<a id="rqdata-API-get_yield_curve"></a>
<a id="rqdata-API-get_yield_curve-params"></a>
<a id="rqdat-API-get_yield_curve-return"></a>
<a id="rqdata-API-get_yield_curve-example"></a>

模块：通用行情、资产与交易日历。来源：`rqdatac/services/market_data.py` 中的 `get_yield_curve`（第 633 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
get_yield_curve(start_date=None, end_date=None, tenor=None, market='cn')
```

获取某个国家市场在一段时间内收益率曲线水平（包含起止日期）。

目前仅支持中国市场。数据为 2002 年至今的中债国债收益率曲线，来源于中央国债登记结算有限责任公司。

## 参数

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，不传入 start_date ,end_date 则 默认返回最近三个月的数据

**`tenor`** — `str, optional`

标准期限，默认返回全部。'0S' - 隔夜，'1M' - 1 个月，'1Y' - 1 年

**`market`** — `str, optional`

默认是中国市场('cn')，目前支持中国市场。

## 返回

pandas.DataFrame
查询时间段内无风险收益率曲线

## 示例

```pycon
>>> get_yield_curve(start_date='20130104', end_date='20140104')
            0S      1M      2M      3M      6M      9M      1Y      2Y      2013-01-04  0.0196  0.0253  0.0288  0.0279  0.0280  0.0283  0.0292  0.0310
2013-01-05  0.0171  0.0243  0.0286  0.0275  0.0277  0.0281  0.0288  0.0305
2013-01-06  0.0160  0.0238  0.0285  0.0272  0.0273  0.0280  0.0287  0.0304
            3Y      4Y   ...        6Y      7Y      8Y      9Y     10Y      2013-01-04  0.0314  0.0318   ...    0.0342  0.0350  0.0353  0.0357  0.0361
2013-01-05  0.0309  0.0316   ...    0.0342  0.0350  0.0352  0.0356  0.0360
2013-01-06  0.0310  0.0315   ...    0.0340  0.0350  0.0352  0.0356  0.0360
...
```
