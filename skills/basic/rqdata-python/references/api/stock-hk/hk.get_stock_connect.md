# hk.get_stock_connect

<a id="rqdata-API-get_stock_connect_hk"></a>
<a id="rqdata-API-get_stock_connect_hk-params"></a>
<a id="rqdata-API-get_stock_connect_hk-return"></a>
<a id="rqdata-API-get_stock_connect_hk-example"></a>

模块：港股。来源：`rqdatac_hk/api.py` 中的 `get_stock_connect`（第 402 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_hk` 扩展包。CLI 无需安装此 Python 扩展。

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
hk.get_stock_connect(order_book_ids=None, start_date=None, end_date=None, channel='total', fields=None, market='hk')
```

获取港股通持股信息

## 参数

**`order_book_ids`** — `str | list[str], optional`

单个或多个股票代码，例如 '00700.XHKG'。默认 None，返回指定渠道的全部标的。

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，默认 None。起止日期均不指定时查询最近三个月；仅指定结束日期时，开始日期取结束日期前三个月。

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，默认 None。起止日期均不指定时截止到当天；仅指定开始日期时，结束日期取开始日期后三个月。

**`channel`** — `str, optional`

港股通交易渠道，默认为 'total'。sh 为沪港通，sz 为深港通，total 为两地合计，all 为三个渠道分别返回。

**`fields`** — `str | list[str], optional`

返回字段，默认 None，返回全部字段。可选 channel、shares_holding、holding_ratio、adjusted_holding_ratio。

**`market`** — `str, optional`

市场代码，默认为 'hk'，仅支持香港市场。

## 返回

pandas.DataFrame | None
无数据时返回 None；否则以 (order_book_id, date) 为多层索引，默认包含以下数据列：

- channel: 港股通交易渠道

- shares_holding: 持股量（股）

- holding_ratio: 持股比例

- adjusted_holding_ratio: 调整后持股比例

## 示例

查询腾讯控股的港股通合计持股，展示前两条记录：

```pycon
>>> rqdatac.hk.get_stock_connect(
...     '00700.XHKG',
...     start_date='2025-01-02',
...     end_date='2025-01-06',
... )
                         channel  shares_holding  holding_ratio  adjusted_holding_ratio
order_book_id date
00700.XHKG    2025-01-02   total     933510489.0          10.10                 10.1194
              2025-01-03   total     934324860.0          10.12                 10.1283
...
```
