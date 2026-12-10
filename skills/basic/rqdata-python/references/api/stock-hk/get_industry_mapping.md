# get_industry_mapping

<a id="rqdata-API-get_industry_mapping_hk"></a>
<a id="rqdata-API-get_industry_mapping_hk-params"></a>
<a id="rqdata-API-get_industry_mapping_hk-return"></a>
<a id="rqdata-API-get_industry_mapping_hk-example"></a>

模块：港股。来源：`rqdatac/services/shenwan.py` 中的 `get_industry_mapping`（第 452 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
get_industry_mapping(source='citics_2019', date=None, market='cn')
```

通过传入分类依据，获得对应的一二三级行业代码和名称

## 参数

**`source`** — `str, optional`

分类依据。 citics: 中信, gildata: 聚源,citics_2019:中信 2019 分类,默认 source='citics_2019'.注意：citics 为中信 2019 年新的行业分类未发布前的分类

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

当 market='hk' 且 source='hsi' 时，还包含：

- first_industry_name_en : str, 一级行业英文名称

- second_industry_name_en : str, 二级行业英文名称

- third_industry_name_en : str, 三级行业英文名称

## 示例

得到当前行业分类的概览：

```pycon
>>> get_industry_mapping()
     first_industry_code first_industry_name second_industry_code second_industry_name third_industry_code third_industry_name
0                    10                石油石化                 1010                 石油开采              101010                石油开采
1                    10                石油石化                 1020                 石油化工              102010                  炼油
2                    10                石油石化                 1020                 石油化工              102040             油品销售及仓储
3                    10                石油石化                 1020                 石油化工              102050                其他石化
4                    10                石油石化                 1030                 油田服务              103010                油田服务
5                    11                  煤炭                 1110               煤炭开采洗选              111010                 动力煤
```
