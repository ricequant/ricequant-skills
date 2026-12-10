# econ.get_factors

<a id="rqdata-API-econ-get_factors"></a>
<a id="rqdata-API-econ-get_factors-param"></a>
<a id="rqdata-API-econ-get_factors-return"></a>
<a id="rqdata-API-econ-get_factors-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `get_factors`（第 20 行）。

相关资料：[宏观与财务因子清单](../../factors/index.md)

原官方文档将此接口标记为“即将废弃”；当前 Skill 保留其调用说明。

```python
econ.get_factors(factors, start_date, end_date, market='cn')
```

获取宏观因子数据。

## 参数

**`factors`** — `str | list[str]`

宏观因子名称，<../../factors/source/macro-factors.xlsx>（见文档）

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

起始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

截止日期

**`market`** — `str, optional`

(Default value = "cn")

## 返回

pandas.DataFrame
索引为 (factor, info_date)。
索引项说明：factor（str）；info_date（pandas.Timestamp）。
包含以下数据列：

- start_date : pandas.Timestamp

- end_date : pandas.Timestamp

- value : float

- rice_create_tm : pandas.Timestamp

## 示例

- 获取工业品出厂价格指数 PPI*当月同比*(上年同月=100)在 2017-08-01 到 2018-08-01 数据。

```pycon
>>> econ.get_factors(factors='工业品出厂价格指数PPI_当月同比_(上年同月=100)', start_date='20170801', end_date='20180801')
```

start_date   end_date  value      rice_create_tm
factor                       info_date
工业品出厂价格指数PPI_当月同比_(上年同月=100) 2017-08-09 2017-07-01 2017-07-31  105.5 2023-05-06 20:25:46
                             2017-09-09 2017-08-01 2017-08-31  106.3 2023-05-06 20:25:46
                             2017-10-16 2017-09-01 2017-09-30  106.9 2023-05-06 20:25:46
                             ...
