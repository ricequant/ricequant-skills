# get_investor_ra

<a id="rqdata-API-get-investor-ra"></a>
<a id="rqdata-API-get-investor-ra-params"></a>
<a id="rqdata-API-get-investor-ra-return"></a>
<a id="rqdata-API-get-investor-ra-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/stock_status.py` 中的 `get_investor_ra`（第 1114 行）。

```python
get_investor_ra(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取合约投资者关系活动数据

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，给出单个或多个 order_book_id

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期。注：如使用开始日期，则必填结束日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期。注：若使用结束日期，则开始日期必填

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 (order_book_id, info_date)。
索引项说明：info_date（pandas.Timestamp, 信息发布日期）。
包含以下数据列：

- participant : str, 参与人员

- institution : str, 调研机构

- detail : str, 与会描述

- reception_date : pandas.Timestamp, 接待日期

- activity_category : str, 活动类别

- place : str, 接待地点

- receptionist : str, 上市公司接待人员

- rice_create_tm : pandas.Timestamp, 米筐入库时间

## 示例

获取单个合约投资者关系活动数据

```pycon
>>> rqdatac.get_investor_ra('002458.XSHE')
                            participant  institute  detail  reception_date  activity_category  rice_create_tm
order_book_id info_date
002458.XSHE   2026-04-26          刘达    毕升私募基金   None     2026-04-24            特定对象调研  2026-04-30 14:55:12
              2026-04-26          刘超      庄信投资   None     2026-04-24            特定对象调研  2026-04-30 14:55:12
              2026-04-26         刘海波      庄信投资   None     2026-04-24            特定对象调研  2026-04-30 14:55:12
              2026-04-26         戴建国      睿诚投资   None     2026-04-24            特定对象调研  2026-04-30 14:55:12
              2026-04-26         黎松亭      睿诚投资   None     2026-04-24            特定对象调研  2026-04-30 14:55:12
              2026-04-26         王远洋    启铼私募基金   None     2026-04-24            特定对象调研  2026-04-30 14:55:12
              2026-04-26         陈远望    北京国际信托   None     2026-04-24            特定对象调研  2026-04-30 14:55:12
              2026-04-26         苟延杰     个人投资者   None     2026-04-24            特定对象调研  2026-04-30 14:55:12
```
