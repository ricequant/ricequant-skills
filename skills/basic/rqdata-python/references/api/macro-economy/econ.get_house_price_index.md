# econ.get_house_price_index

<a id="rqdata-API-econ-get_house_price_index"></a>
<a id="rqdata-API-econ-get_house_price_index-param"></a>
<a id="rqdata-API-econ-get_house_price_index-return"></a>
<a id="rqdata-API-econ-get_house_price_index-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `get_house_price_index`（第 1445 行）。

```python
econ.get_house_price_index(start_date=None, end_date=None, city=None, fields=None, market='cn')
```

获取新房价指数因子数据

## 参数

**`start_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp | None`

查询起始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp | None`

查询截止日期 start_date/end_date都不传则默认返回最近三个月数据

**`city`** — `str | list[str] | None`

城市，不指定默认返回所有城市

**`fields`** — `str | list[str] | None`

宏观因子名称，默认返回全部。可选名称包括:
'新建商品住宅价格指数_环比', '新建商品住宅价格指数_同比', '二手住宅价格指数_环比', '二手住宅价格指数_同比'

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pandas.DataFrame
MultiIndex(city, end_date)

- info_date : pandas.Timestamp, 信息发布日期

- rice_create_tm : pandas.Timestamp, 米筐入库时间

- 新建商品住宅价格指数_环比 : float, 新建商品住宅价格指数环比。

- 新建商品住宅价格指数_同比 : float, 新建商品住宅价格指数同比。

- 二手住宅价格指数_环比 : float, 二手住宅价格指数环比。

- 二手住宅价格指数_同比 : float, 二手住宅价格指数同比。

## 示例

获取 新建商品住宅价格指数_环比 20260101 ~ 20260731 上海 的数据

```pycon
>>> econ.get_house_price_index(20260101, 20260731, '上海', '新建商品住宅价格指数_环比')
                 新建商品住宅价格指数_环比  info_date      rice_create_tm
city end_date
上海   2026-01-31          100.0 2026-02-13 2026-08-31 10:55:28
     2026-02-28          100.2 2026-03-16 2026-08-31 10:55:28
     2026-03-31          100.3 2026-04-16 2026-08-31 10:55:28
     2026-04-30          100.4 2026-05-18 2026-08-31 10:55:28
     2026-05-31          100.2 2026-06-16 2026-08-31 10:55:28
     2026-06-30          100.3 2026-07-15 2026-08-31 10:55:28
     2026-07-31          100.2 2026-08-17 2026-08-31 10:55:28
```
