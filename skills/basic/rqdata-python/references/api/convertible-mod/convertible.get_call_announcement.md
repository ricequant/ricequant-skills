# convertible.get_call_announcement

<a id="rqdata-API-convertible-get_call_announcement"></a>
<a id="rqdata-API-convertible-get_call_announcement-params"></a>
<a id="rqdata-API-convertible-get_call_announcement-return"></a>
<a id="rqdata-API-convertible-get_call_announcement-example"></a>

模块：可转债。来源：`rqdatac/services/convertible.py` 中的 `get_call_announcement`（第 1170 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
convertible.get_call_announcement(order_book_ids, start_date=None, end_date=None, market='cn')
```

查询可转债赎回提示性公告数据，包含赎回和不赎回的信息

## 参数

**`order_book_ids`** — `str | list[str]`

可转债合约代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

查询起始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

查询截止日期，start_date ,end_date 不传参数时默认返回所有数据

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pd.DataFrame
索引为 (order_book_id, info_date)。

包含以下字段：

- first_info_date : pd.Timestamp - 首次发布赎回公告日

- if_call : bool - 是否赎回

- if_issuer_call : bool - 是否发行人赎回 True-发行人赎回，False-到期赎回

- call_price : float - 赎回价格(扣税,元/张)

- call_price_before_tax : float - 赎回价格(含税,元/张)

- stop_exe_start_date : pd.Timestamp - 触发不行权区间起始日

- stop_exe_end_date : pd.Timestamp - 触发不行权区间截止日

- update_time : pd.Timestamp - 数据入库时间

## 示例

获取指定可转债 id 赎回提示性公告数据

```pycon
>>> convertible.get_call_announcement('113541.XSHG')
                                update_time   call_price  if_call  first_info_date  stop_exe_start_date call_price_before_tax stop_exe_end_date
order_book_id   info_date
113541.XSHG 2021-11-23  2021-11-22 17:09:26         NaN     False            NaT          2021-11-23                   NaN        2022-05-22
            2022-06-14  2022-06-14 00:00:00     100.746 True     2022-05-24                 NaT               100.932               NaT
```
