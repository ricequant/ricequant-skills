# econ.get_interbank_pledged_repo_rate

<a id="rqdata-API-econ-get_interbank_pledged_repo_rate"></a>
<a id="rqdata-API-econ-get_interbank_pledged_repo_rate-param"></a>
<a id="rqdata-API-econ-get_interbank_pledged_repo_rate-return"></a>
<a id="rqdata-API-econ-get_interbank_pledged_repo_rate-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `get_interbank_pledged_repo_rate`（第 257 行）。

```python
econ.get_interbank_pledged_repo_rate(start_date=None, end_date=None, fields=None, market='cn')
```

获取银行间质押式回购加权利率

## 参数

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`fields`** — `str | list[str]`

标准期限，默认返回全部。可选字段DR001, DR007, DR014, DR021, DR1M, DR4M
DR001 - 隔夜回购加权平均利率
DR007 - 7天期回购加权平均利率
DR014 - 14天期回购加权平均利率
DR021 - 21天期回购加权平均利率
DR1M - 1个月期回购加权平均利率
DR4M - 4个月期回购加权平均利率

**`market`** — `str, optional`

默认是中国市场('cn')，目前支持中国市场。

## 返回

pandas.DataFrame - index为date, columns为品种名称

- DR001 : float, 隔夜回购加权平均利率

- DR007 : float, 7天期回购加权平均利率

- DR014 : float, 14天期回购加权平均利率

- DR021 : float, 21天期回购加权平均利率

- DR1M : float, 1个月期回购加权平均利率

- DR4M : float, 4个月期回购加权平均利率

## 示例

获取某天银行间质押式回购加权利率数据

```pycon
>>> econ.get_interbank_pledged_repo_rate(20260608, 20260608)
               DR001     DR007     DR014     DR021      DR1M    DR4M
date
2026-06-08  0.013675  0.014031  0.013893  0.013887  0.013433  0.0136
```
