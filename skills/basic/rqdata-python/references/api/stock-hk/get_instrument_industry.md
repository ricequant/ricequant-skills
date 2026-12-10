# get_instrument_industry

<a id="rqdata-API-get_instrument_industry_hk"></a>
<a id="rqdata-API-get_instrument_industry_hk-params"></a>
<a id="rqdata-API-get_instrument_industry_hk-return"></a>
<a id="rqdata-API-get_instrument_industry_hk-example"></a>

模块：港股。来源：`rqdatac/services/shenwan.py` 中的 `get_instrument_industry`（第 347 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
get_instrument_industry(order_book_ids, source='citics_2019', level=1, date=None, market='cn')
```

获取股票的指定行业分类

通过 order_book_id 传入，拿到某个日期的该股票指定的行业分类

## 参数

**`order_book_ids`** — `str | list[str]`

股票合约代码，可输入 order_book_id, order_book_id list

**`source`** — `str, optional`

分类依据。citics_2019 - 中信新分类（2019 发布）, citics - 中信旧分类（退役中）, gildata -聚源。 默认 source='citics_2019'.

**`level`** — `int, optional`

行业分类级别，共三级，默认返回一级分类。参数 0,1,2,3 一一对应，其中 0 返回三级分类完整情况
当 source='citics_2019' 时，level 可传入'citics_sector' 获取该股票的衍生板块及风格归属

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询日期，默认为当前最新日期

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；'hk' - 香港市场

## 返回

pandas.DataFrame
包含以下字段：

- first_industry_code : str, 一级行业代码

- first_industry_name : str, 一级行业名称

- second_industry_code : str, 二级行业代码

- second_industry_name : str, 二级行业名称

- third_industry_code : str, 三级行业代码

- third_industry_name : str, 三级行业名称

当 market='hk' 且 source='hsi' 时，还包含对应级别的英文行业名称：

- first_industry_name_en : str, 一级行业英文名称

- second_industry_name_en : str, 二级行业英文名称

- third_industry_name_en : str, 三级行业英文名称

## 示例

得到当前股票所对应的一级行业：

```pycon
>>> get_instrument_industry('000001.XSHE')
                   first_industry_code first_industry_name
order_book_id
000001.XSHE                    40                  银行
```

得到当前股票组所对应的中信行业的全部分类：

```pycon
>>> get_instrument_industry(['000001.XSHE','000002.XSHE'],source='citics_2019',level=0)
              first_industry_code first_industry_name second_industry_code second_industry_name third_industry_code third_industry_name
order_book_id
000001.XSHE                    40                  银行                 4020            全国性股份制银行Ⅱ              402010           全国性股份制银行Ⅲ
000002.XSHE                    42                 房地产                 4210             房地产开发和运营              421010              住宅物业开发
```
