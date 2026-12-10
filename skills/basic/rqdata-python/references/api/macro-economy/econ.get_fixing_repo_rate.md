# econ.get_fixing_repo_rate

<a id="rqdata-API-econ-get_fixing_repo_rate"></a>
<a id="rqdata-API-econ-get_fixing_repo_rate-param"></a>
<a id="rqdata-API-econ-get_fixing_repo_rate-return"></a>
<a id="rqdata-API-econ-get_fixing_repo_rate-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `get_fixing_repo_rate`（第 189 行）。

```python
econ.get_fixing_repo_rate(start_date=None, end_date=None, fields=None, market='cn')
```

获取回购定盘利率

## 参数

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`fields`** — `str | list[str]`

标准期限，默认返回全部。可选字段FR001, FR007, FR014, FDR001, FDR007, FDR014
FR001 - 银行间隔夜回购定盘利率
FR007 - 银行间7天回购定盘利率
FR014 - 银行间14天回购定盘利率
FDR001 - 银银间隔夜回购定盘利率
FDR007 - 银银间7天回购定盘利率
FDR014 - 银银间14天回购定盘利率

**`market`** — `str, optional`

默认是中国市场('cn')，目前支持中国市场。

## 返回

pandas.DataFrame - index为date, columns为品种名称

- FR001 : float, 银行间隔夜回购定盘利率

- FR007 : float, 银行间7天回购定盘利率

- FR014 : float, 银行间14天回购定盘利率

- FDR001 : float, 银银间隔夜回购定盘利率

- FDR007 : float, 银银间7天回购定盘利率

- FDR014 : float, 银银间14天回购定盘利率

## 示例

获取某天回购定盘利率数据

```pycon
>>> econ.get_fixing_repo_rate(20260610, 20260610)
             FR001   FR007   FR014  FDR001  FDR007  FDR014
date
2026-06-10  0.0143  0.0142  0.0142   0.014  0.0141  0.0141
```
