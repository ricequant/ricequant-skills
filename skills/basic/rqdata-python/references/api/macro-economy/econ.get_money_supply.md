# econ.get_money_supply

<a id="rqdata-API-econ-get_money_supply"></a>
<a id="rqdata-API-econ-get_money_supply-param"></a>
<a id="rqdata-API-econ-get_money_supply-return"></a>
<a id="rqdata-API-econ-get_money_supply-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `get_money_supply`（第 123 行）。

```python
econ.get_money_supply(start_date=None, end_date=None, market='cn')
```

获取货币供应量信息

## 参数

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，默认为去年的查询当日（基准为信息公布日）。

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，默认为查询当日。

**`market`** — `str, optional`

(Default value = "cn")

## 返回

pandas.DataFrame
索引为 info_date。
索引项说明：info_date（pandas.Timestamp, 消息公布日期）。
包含以下数据列：

- effective_date : pandas.Timestamp, 货币供应量生效日期

- m2 : float

- m1 : float

- m0 : float

- m2_growth_yoy : float

- m1_growth_yoy : float

- m0_growth_yoy : float

## 示例

```pycon
>>> econ.get_money_supply(start_date='20180801', end_date='20181017')
```

effective_date    m2     m1     m0    m2_growth_yoy  m1_growth_yoy  m0_growth_yoy
info_date
2018-09-21  2018-08-31  178867043.0  53832464.0  6977539.0  0.082  0.039  0.033
2018-08-16  2018-07-31  177619611.0  53662429.0  6953059.0  0.085  0.051  0.036
