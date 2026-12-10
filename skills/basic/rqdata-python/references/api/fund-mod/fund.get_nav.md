# fund.get_nav

<a id="rqdata-API-fund-get_nav"></a>
<a id="rqdata-API-fund-get_nav-params"></a>
<a id="rqdata-API-fund-get_nav-return"></a>
<a id="rqdata-API-fund-get_nav-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_nav`（第 382 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_nav(order_book_ids, start_date=None, end_date=None, fields=None, market='cn')
```

获取基金净值信息

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询的开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询的结束日期，start_date ,end_date 不传参数时默认返回所有数据

**`fields`** — `str | list[str], optional`

查询字段，可选字段见下方返回，默认返回所有字段

**`market`** — `str, optional`

默认是中国内地市场('cn') 。

## 返回

pandas.DataFrame | None
以 (order_book_id, datetime) 为索引，列为查询的净值字段。
无数据时返回 None。
包含以下字段：

- unit_net_value : float, 单位净值

- acc_net_value : float, 累计单位净值

- adjusted_net_value : float, 复权净值

- change_rate : float, 涨跌幅

- daily_profit : float, 每万元收益

- weekly_yield : float, 7 日年化收益率

## 示例

```pycon
>>> fund.get_nav(
...     ['000003', '519505'],
...     start_date=20200910,
...     end_date=20200917,
...     fields=['unit_net_value', 'daily_profit'],
... )
                          unit_net_value  daily_profit
order_book_id datetime
000003        2020-09-10           0.912           NaN
              2020-09-11           0.915           NaN
...
```
