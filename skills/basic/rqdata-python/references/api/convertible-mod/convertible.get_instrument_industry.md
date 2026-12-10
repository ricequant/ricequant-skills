# convertible.get_instrument_industry

<a id="rqdata-API-convertible-get_instrument_industry"></a>
<a id="rqdata-API-convertible-get_instrument_industry-params"></a>
<a id="rqdata-API-convertible-get_instrument_industry-return"></a>
<a id="rqdata-API-convertible-get_instrument_industry-example"></a>

模块：可转债。来源：`rqdatac/services/convertible.py` 中的 `get_instrument_industry`（第 823 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
convertible.get_instrument_industry(order_book_ids, source='citics', level=1, date=None, market='cn')
```

获取某个日期转债所属的行业分类，**转债行业分类即为对应正股上市公司行业分类**

## 参数

**`order_book_ids`** — `str | list[str]`

可转债合约代码

**`source`** — `str, optional`

指定行业分标准，默认为 citics；
`citics`- 中信 2010 行业分类， `citics_2019` - 中信 2019 行业分类, `gildata` - 聚源行业分类

**`level`** — `int, optional`

行业分类级别，共三级，默认返回一级分类。参数 0,1,2,3 一一对应，其中 0 返回三级分类完整情况

**`date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

行业分类指定查询日期，默认为当前最新，获取转债对应正股指定日期行业分类

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pd.DataFrame
包含以下字段的DataFrame：

- first_industry_code : int - 一级行业分类代码

- first_industry_name : str - 一级行业分类名称

- second_industry_code : int - 二级行业分类代码

- second_industry_name : str - 二级行业分类名称

- third_industry_code : int - 三级行业分类代码

- third_industry_name : str - 三级行业分类名称

## 示例

获取当前转债所对应的中信一级行业分类

```pycon
>>> convertible.get_instrument_industry('113029.XSHG')
first_industry_code first_industry_name
order_book_id
113029.XSHG 27  电力设备
```
