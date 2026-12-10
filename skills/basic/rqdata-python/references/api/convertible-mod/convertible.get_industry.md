# convertible.get_industry

<a id="rqdata-API-convertible-get_industry"></a>
<a id="rqdata-API-convertible-get_industry-params"></a>
<a id="rqdata-API-convertible-get_industry-return"></a>
<a id="rqdata-API-convertible-get_industry-example"></a>

模块：可转债。来源：`rqdatac/services/convertible.py` 中的 `get_industry`（第 878 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
convertible.get_industry(industry, source='citics', date=None, market='cn')
```

通过传入行业名称、行业指数代码或者行业代号，拿到指定行业的转债列表

## 参数

**`industry`** — `str`

对应行业分类名称

**`source`** — `str, optional`

指定行业分标准，默认为 citics；
`citics`- 中信 2010 行业分类， `citics_2019` - 中信 2019 行业分类, `gildata` - 聚源行业分类

**`date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

行业分类指定查询日期。
默认返回该行业所有转债列表；指定日期返回指定行业分类下该日期仍在上市状态下的转债列表；

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

list
所属目标行业的可转债order_book_id列表

## 示例

获取指定行业分类、日期上市状态可转债 id 列表

```pycon
>>> convertible.get_industry(industry='电气设备',source='citics_2019',date='2020-01-26')
['113505.XSHG',
 '113546.XSHG',
 '113549.XSHG',
 '123014.XSHE',
 '123030.XSHE',
 '123034.XSHE',
 '128018.XSHE',
 '128042.XSHE',
 '128089.XSHE']
```
