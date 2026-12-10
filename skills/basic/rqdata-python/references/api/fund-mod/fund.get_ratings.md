# fund.get_ratings

<a id="rqdata-API-fund-get_ratings"></a>
<a id="rqdata-API-fund-get_ratings-params"></a>
<a id="rqdata-API-fund-get_ratings-return"></a>
<a id="rqdata-API-fund-get_ratings-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_ratings`（第 868 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_ratings(order_book_ids, date=None, market='cn')
```

获取基金评级信息

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询日期，回溯获取距离指定日期最近的数据。如不指定日期，则获取所有日期的数据

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pandas.DataFrame | None
索引为 (order_book_id, datetime)；datetime 为评级日期。无数据时返回 None。
包含以下数据列：

- zs : float, 招商评级

- sh3 : float, 上海证券评级三年期

- sh5 : float, 上海证券评级五年期

- jajx : float, 济安金信评级

## 示例

```pycon
>>> fund.get_ratings('202101')
                          zs  sh3  sh5  jajx
order_book_id datetime
202101        2009-12-31 NaN  NaN  NaN   3.0
              2010-03-31 NaN  NaN  NaN   3.0
...
```
