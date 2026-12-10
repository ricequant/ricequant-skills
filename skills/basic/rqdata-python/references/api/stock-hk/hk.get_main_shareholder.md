# hk.get_main_shareholder

<a id="rqdata-API-hk_get_main_shareholder"></a>
<a id="rqdata-API-hk_get_main_shareholder-params"></a>
<a id="rqdata-API-hk_get_main_shareholder-return"></a>
<a id="rqdata-API-hk_get_main_shareholder-example"></a>

模块：港股。来源：`rqdatac_hk/api.py` 中的 `get_main_shareholder`（第 550 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_hk` 扩展包。CLI 无需安装此 Python 扩展。

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
hk.get_main_shareholder(order_book_ids, start_date=None, end_date=None, market='hk')
```

获取港股主要股东数据。例如包括股东名称、持股比例、股东属性等信息。

同一股东会有多种股票类型的情况，已按股东名称合并后再按占总股本比例降序排名；
并列同名次、后续名次跳号。仅包含好仓。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，默认 None。起止日期均不指定时查询最近一年；仅指定结束日期时，开始日期取结束日期前一年。 按 info_date 筛选。

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，默认 None。起止日期均不指定时截止到当天；仅指定开始日期时，结束日期取开始日期后一年。 按 info_date 筛选。

**`market`** — `str, optional`

市场代码，默认为 'hk'，仅支持香港市场。

## 返回

pandas.DataFrame | None
索引项说明：info_date（pandas.Timestamp, 公告发布日）。
无数据时返回 None；否则以 (order_book_id, info_date) 为多层索引，包含以下数据列：

- end_date : pandas.Timestamp - 截止日期

- rank : int - 排名

- shareholder_name : str - 股东名称

- shareholder_attr : str - 股东属性，取值为自然人、企业、证券品种、其他

- stock_types : str - 股票类型，多个类型以 | 分隔，如 `普通股-A类|普通股-B类`

- holding_volume : float - 持股量（股）

- hold_percent_total : float - 占总股本比例（%）

- hold_percent_hk : float - 占港股股本比例（%）

## 示例

查询 00700.XHKG 在 2026 年第二季度公告的主要股东数据，展示前两条记录：

```pycon
>>> rqdatac.hk.get_main_shareholder(
...     '00700.XHKG',
...     start_date='2026-04-01',
...     end_date='2026-06-30',
... )
                           end_date  rank               shareholder_name  ... holding_volume hold_percent_total  hold_percent_hk
order_book_id info_date                                                   ...
00700.XHKG    2026-04-09 2025-12-31     1        MIH TC Holdings Limited  ...   2.079512e+09            22.8011          22.8011
              2026-04-09 2025-12-31     2  Advance Data Services Limited  ...   7.098597e+08             7.7833           7.7833
...
```
