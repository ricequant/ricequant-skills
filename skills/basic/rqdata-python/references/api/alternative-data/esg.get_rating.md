# esg.get_rating

<a id="rqdata-API-esg_get_rating"></a>
<a id="rqdata-API-esg_get_rating-params"></a>
<a id="rqdata-API-esg_get_rating-return"></a>
<a id="rqdata-API-esg_get_rating-example"></a>

模块：一致预期、新闻与 ESG。来源：`rqdatac_esg/api.py` 中的 `get_rating`（第 48 行）。

Python 使用本接口需安装 `rqdatac_esg` 扩展包。CLI 无需安装此 Python 扩展。

```python
esg.get_rating(order_book_ids, start_date=None, end_date=None, level=None, type=None)
```

获取个股 ESG 评价数据

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，输入 order_book_id 或 order_book_id list。

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询开始日期，默认 None。起止日期均不指定时查询全部可用时段；仅指定结束日期时，开始日期取结束日期前三个月。

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询结束日期，默认 None。起止日期均不指定时不限制结束日期；仅指定开始日期时，结束日期取开始日期后三个月。

**`level`** — `int | list[int], optional`

ESG 评价级别，默认 None，返回全部级别。0 为 ESG 综合评价，1 为一级维度，2 为二级维度；可传入单个级别或级别列表。

**`type`** — `str | list[str], optional`

默认 None，返回全部类别。可传入 'E'（环境）、'S'（社会责任）、'G'（治理）或其列表。
该参数仅筛选一级和二级维度；只要 level 包含 0，均会返回 ESG 综合评价。

## 返回

pandas.DataFrame | None
无数据时返回 None。DataFrame 使用 (order_book_id, rating_date, name) 作为多层索引：

- order_book_id : str, 股票代码

- rating_date : pandas.Timestamp, 评价日期

- name : str, 单个评价的名称（取值列表：esg_overall, environmental, social, governance, environment_management, resources_efficiency, environment_discharge, climate_change, human_capital, health_and_safety, product_liability, business_innovation, social_capital, governance_structure, shareholders, compliance, audit, transparency）

数据列：

- rice_create_time : pandas.Timestamp, 米筐数据入库时间

- type : str, 评价所属纵向维度（E/S/G，ESG 综合评价为空字符串）

- level : int, 评价所属横向维度（0/1/2）

- rating : str, 评级等级

- score : numeric, 评价得分

## 示例

查询指定月份的 ESG 综合评价，展示前两条记录：

```pycon
>>> rqdatac.esg.get_rating(
...     '000039.XSHE',
...     start_date='2024-01-01',
...     end_date='2024-02-29',
...     level=0,
... )
                                         rice_create_time  score rating  level type
order_book_id rating_date name
000039.XSHE   2024-01-31  esg_overall 2024-02-27 14:46:47  85.63    AAA      0
              2024-02-29  esg_overall 2024-04-03 10:58:31  85.84    AAA      0
...
```

查询环境类别的一级维度评价，展示前两条记录：

```pycon
>>> rqdatac.esg.get_rating(
...     '000039.XSHE',
...     start_date='2024-01-01',
...     end_date='2024-02-29',
...     level=1,
...     type='E',
... )
                                           rice_create_time  score rating  level type
order_book_id rating_date name
000039.XSHE   2024-01-31  environmental 2024-02-27 14:46:47  98.18    AAA      1    E
              2024-02-29  environmental 2024-04-03 10:58:31  98.18    AAA      1    E
...
```
