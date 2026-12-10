# hk.get_southbound_eligible_secs

<a id="rqdata-API-get_southbound_eligible_secs_hk"></a>
<a id="rqdata-API-get_southbound_eligible_secs_hk-params"></a>
<a id="rqdata-API-get_turget_southbound_eligible_secs_hknover_rate_hk-return"></a>
<a id="rqdata-API-get_southbound_eligible_secs_hk-example"></a>

模块：港股。来源：`rqdatac_hk/api.py` 中的 `get_southbound_eligible_secs`（第 235 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_hk` 扩展包。CLI 无需安装此 Python 扩展。

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
hk.get_southbound_eligible_secs(trading_type='sh', date=None, start_date=None, end_date=None, market='hk')
```

获取港股通成分股数据

## 参数

**`trading_type`** — `str, optional`

默认为 'sh'（沪港通），也可传入 'sz'（深港通）。

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

单日查询日期，默认 None，使用当天日期回溯最近的成分股记录。不能与日期范围同时指定。

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

指定开始日期，不能和 date 同时指定。

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

指定结束日期，需与 start_date 同时指定且不小于开始日期。

**`market`** — `str, optional`

市场代码，默认为 'hk'，仅支持香港市场。

## 返回

list[str] | dict[datetime.datetime, list[str]] | None
单日查询返回合约代码列表；区间查询返回以交易日为键、合约代码列表为值的字典，不是字典列表。
单日查询无数据或区间内没有交易日时返回 None。

## 示例

查询单日沪港通成分股，展示前三个代码：

```pycon
>>> rqdatac.hk.get_southbound_eligible_secs(trading_type='sh', date=20250929)[:3]
['00001.XHKG', '00002.XHKG', '00003.XHKG']
```

查询两个交易日的深港通成分股，每日仅展示前三个代码：

```pycon
>>> {
...     day: codes[:3]
...     for day, codes in rqdatac.hk.get_southbound_eligible_secs(
...         trading_type='sz',
...         start_date=20250925,
...         end_date=20250926,
...     ).items()
... }
{datetime.datetime(2025, 9, 25, 0, 0): ['00001.XHKG', '00002.XHKG', '00003.XHKG'],
 datetime.datetime(2025, 9, 26, 0, 0): ['00001.XHKG', '00002.XHKG', '00003.XHKG']}
```
