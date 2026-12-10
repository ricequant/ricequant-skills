# get_industry

<a id="rqdata-API-get_industry_hk"></a>
<a id="rqdata-API-get_industry_hk-params"></a>
<a id="rqdata-API-get_industry_hk-return"></a>
<a id="rqdata-API-get_industry_hk-example"></a>

模块：港股。来源：`rqdatac/services/shenwan.py` 中的 `get_industry`（第 190 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
get_industry(industry, source='citics_2019', date=None, market='cn')
```

获取某行业的股票列表

通过传入行业名称、行业指数代码或者行业代号，拿到指定行业的股票列表

## 参数

**`industry`** — `str`

可传入行业名称、行业指数代码或者行业代号

**`source`** — `str, optional`

分类依据。 citics: 中信, gildata: 聚源, citics_2019:中信 2019 分类, 默认 source='citics_2019'. 注意：citics 为中信 2019 年新的行业分类未发布前的分类

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询日期，默认为当前最新日期

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；'hk' - 香港市场

## 返回

list

## 示例

得到当前某一级行业的股票列表：

```pycon
>>> get_industry('银行')
['000001.XSHE',
 '002142.XSHE',
 '002807.XSHE',
 '002839.XSHE',
 '002936.XSHE',
 '002948.XSHE',
 '002958.XSHE',
 '002966.XSHE',
 '600000.XSHG',
 '600015.XSHG',
 '600016.XSHG',
 '600036.XSHG',
 '600908.XSHG',
 '600919.XSHG',
 '600926.XSHG',
 '600928.XSHG',
 '601009.XSHG',
 '601128.XSHG',
 '601166.XSHG',
 '601169.XSHG',
 '601229.XSHG',
 '601288.XSHG',
 '601328.XSHG',
 '601398.XSHG',
 '601577.XSHG',
 '601818.XSHG',
 '601838.XSHG',
 '601860.XSHG',
 '601939.XSHG',
 '601988.XSHG',
 '601997.XSHG',
```
