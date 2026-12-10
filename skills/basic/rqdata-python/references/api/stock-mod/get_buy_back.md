# get_buy_back

<a id="rqdata-API-get-buy-back"></a>
<a id="rqdata-API-get-buy-back-params"></a>
<a id="rqdata-API-get-buy-back-return"></a>
<a id="rqdata-API-get-buy-back-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/market_data.py` 中的 `get_buy_back`（第 1097 行）。

```python
get_buy_back(order_book_ids, start_date=None, end_date=None, fields=None, market='cn')
```

获取回购数据

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

起始日期，默认返回最近三个月数据

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，默认返回最近三个月数据

**`fields`** — `str | list[str], optional`

字段名称，默认返回全部

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 (order_book_id, date)。
包含以下数据列：

- complete_info_date : pandas.Timestamp, 实施完成公告日

- seller : str, 股份被回购方

- procedure : str, 事件进程

- share_type : str, 股份类别

- annoucement_dt : pandas.Timestamp, 公告发布当天的日期时间戳

- buy_back_start_date : pandas.Timestamp, 回购期限起始日

- buy_back_end_date : pandas.Timestamp, 回购期限截至日

- write_off_date : pandas.Timestamp, 回购注销公告日（该字段为空的时候代表这行记录尚未完成注销，有日期的时候代表已完成注销）

- maturity_desc : str, 股份回购期限说明

- buy_back_volume : float, 回购股数(股)(份)

- volume_ceiling : float, 回购数量上限(股)(份)

- volume_floor : float, 回购数量下限(股)(份)

- buy_back_value : float, 回购总金额(元)

- buy_back_price : float, 回购价格(元/股)(元/份)

- price_ceiling : float, 回购价格上限(元)

- price_floor : float, 回购价格下限(元)

- currency : str, 货币单位

- purpose : str, 回购目的

- buy_back_percent : str, 占总股本比例

- value_floor : float, 拟回购资金总额下限(元)

- value_ceiling : float, 拟回购资金总额上限(元)

- buy_back_mode : str, 股份回购方式

- procedure_change_date : pandas.Timestamp, 事件进程变更日期

## 示例

获取某一天的回购数据

```pycon
>>> rqdatac.get_buy_back('000026.XSHE',20200707,20200707)
                            seller procedure complete_info_date share_type     announcement_dt buy_back_start_date  ... buy_back_percent  value_floor value_ceiling  buy_back_mode  procedure_change_date      rice_create_tm
order_book_id date                                                                                                  ...
000026.XSHE   2020-07-07  1名离职激励对象      实施完成         2020-09-16       流通A股 2020-07-06 22:53:21                 NaT  ...         0.000047     89665.26  8.966526e+04           协议回购                   None 2026-07-08 16:42:15
              2020-07-07    社会公众股东      实施完成         2021-03-02         B股 2020-07-06 22:49:42          2020-07-23  ...         0.020640  87780000.00  1.755500e+08           集中竞价                   None 2026-07-08 16:42:15
```
