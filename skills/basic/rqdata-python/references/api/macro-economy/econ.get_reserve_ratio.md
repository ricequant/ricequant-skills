# econ.get_reserve_ratio

<a id="rqdata-API-econ-get_reserve_ratio"></a>
<a id="rqdata-API-econ-get_reserve_ratio-param"></a>
<a id="rqdata-API-econ-get_reserve_ratio-return"></a>
<a id="rqdata-API-econ-get_reserve_ratio-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `get_reserve_ratio`（第 74 行）。

```python
econ.get_reserve_ratio(reserve_type='all', start_date=None, end_date=None, market='cn')
```

获取存款准备金率

## 参数

**`reserve_type`** — `str | list[str], optional`

存款准备金详细类别，默认为 'all'，目前支持 'all', 'major', 'other'

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始查找时间，如 '20180501'，默认为上一年的当天

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

截止查找时间，如 '20180501'，默认为当天

**`market`** — `str, optional`

(Default value = "cn")

## 返回

pandas.DataFrame
索引为 info_date。
索引项说明：info_date（pandas.Timestamp, 消息公布日期）。
包含以下数据列：

- reserve_type : str, 存款准备金类别

- effective_date : pandas.Timestamp, 存款准备金率生效日期

- ratio_floor : float, 存款准备金下限

- ratio_ceiling : float, 存款准备金上限

## 示例

```pycon
>>> econ.get_reserve_ratio(reserve_type='major', start_date='20170101', end_date='20181017')
```

reserve_type                 effective_date    ratio_ceiling  ratio_floor
info_date
2018-10-07    major_financial_institution     2018-10-15    15.0  15.0
2018-04-17    major_financial_institution     2018-04-25    16.0  16.0
