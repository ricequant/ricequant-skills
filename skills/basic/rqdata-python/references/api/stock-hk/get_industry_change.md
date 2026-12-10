# get_industry_change

<a id="rqdata-API-get_industry_change_hk"></a>
<a id="rqdata-API-get_industry_change_hk-params"></a>
<a id="rqdata-API-get_industry_change_hk-return"></a>
<a id="rqdata-API-get_industry_change_hk-example"></a>

模块：港股。来源：`rqdatac/services/shenwan.py` 中的 `get_industry_change`（第 281 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
get_industry_change(industry, source='citics_2019', level=None, market='cn')
```

获取某行业的股票纳入剔除日期

通过传入行业名称、行业指数代码或者行业代号，拿到指定行业的股票纳入剔除日期

## 参数

**`industry`** — `str`

可传入行业名称、行业指数代码或者行业代号

**`source`** — `str, optional`

分类依据。 citics_2019 - 中信新分类（2019 发布）, citics - 中信旧分类（退役中）, gildata -聚源。 默认 source='citics_2019'.

**`level`** — `int, optional`

行业分类级别，共三级，默认一级分类。参数 1,2,3 一一对应

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；'hk' - 香港市场

## 返回

pandas.DataFrame
包含以下字段：

- start_date : pandas.Timestamp, 起始日期

- cancel_date : pandas.Timestamp, 取消日期，2200-12-31 表示未披露

## 示例

得到当前某一级行业的股票纳入剔除日期：

```pycon
>>> get_industry_change(industry='银行', level=1,source='citics_2019')
start_date cancel_date
order_book_id
601988.XSHG   2019-12-02  2200-12-31
601398.XSHG   2019-12-02  2200-12-31
601328.XSHG   2019-12-02  2200-12-31
601939.XSHG   2019-12-02  2200-12-31
601288.XSHG   2019-12-02  2200-12-31
```
