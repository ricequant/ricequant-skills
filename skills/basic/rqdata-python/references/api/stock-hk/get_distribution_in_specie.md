# get_distribution_in_specie

<a id="rqdata-API-get_distribution_in_specie"></a>
<a id="rqdata-API-get_distribution_in_specie-params"></a>
<a id="rqdata-API-get_distribution_in_specie-return"></a>
<a id="rqdata-API-get_distribution_in_specie-example"></a>

模块：港股。来源：`rqdatac_hk/api.py` 中的 `get_distribution_in_specie`（第 476 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_hk` 扩展包。CLI 无需安装此 Python 扩展。

```python
hk.get_distribution_in_specie(order_book_ids, start_date=None, end_date=None, fields=None)
```

获取港股实物分红数据

## 参数

**`order_book_ids`** — `str | list[str]`

股票合约代码，如 '00001.XHKG' 或 ['00001.XHKG', '00002.XHKG']

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

按初始信息发布日期 info_date 筛选的开始日期，默认 None，不限制起始日期。

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

按初始信息发布日期 info_date 筛选的结束日期，默认 None，不限制结束日期。

**`fields`** — `str | list[str], optional`

返回字段，默认 None，返回全部可选字段。

## 返回

pandas.DataFrame | None
索引项说明：order_book_id（str, 分派方港股合约代码）；info_date（pandas.Timestamp, 初始信息发布日期）。
无数据时返回 None；否则以 (order_book_id, info_date) 为多层索引，包含以下数据列：

- end_date : pd.Timestamp - 截止日期

- ex_dividend_date : pd.Timestamp - 除净日

- dist_deliver_date : pd.Timestamp - 实物分派相关公司股票寄发日

- event_procedure : str - 事件进程

- div_base : float - 派实物比例 X送Y 中的 X

- div_qty : float - 派实物比例 X送Y 中的 Y

- dist_security_name : str - 实物分派相关公司名称

- dist_order_book_id : str - 实物分派相关公司证券代码

- dist_listing_date : pd.Timestamp - 实物分派相关公司股票上市日

- statement : str - 分红方案说明

- rice_create_tm : pd.Timestamp - 米筐入库时间

## 示例

查询实物分红，仅展示前两条记录的分派证券、数量和事件进程：

```pycon
>>> rqdatac.hk.get_distribution_in_specie(
...     '01141.XHKG',
... )[['dist_order_book_id', 'div_qty', 'event_procedure']]
                         dist_order_book_id  div_qty event_procedure
order_book_id info_date
01141.XHKG    2017-03-08         00139.XHKG  645.805            方案实施
              2017-03-08         00572.XHKG  167.664            方案实施
...
```
