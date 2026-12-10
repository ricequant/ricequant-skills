# fund.get_asset_allocation

<a id="rqdata-API-fund-get_asset_allocation"></a>
<a id="rqdata-API-fund-get_asset_allocation-params"></a>
<a id="rqdata-API-fund-get_asset_allocation-return"></a>
<a id="rqdata-API-fund-get_asset_allocation-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_asset_allocation`（第 810 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_asset_allocation(order_book_ids, date=None, market='cn')
```

获取基金资产配置

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询日期，查询日期和报告期去比较,回溯获取距离指定日期最近的报告期数据。如不指定日期，则获取所有日期的数据

**`market`** — `str, optional`

默认是中国内地市场('cn') 。

## 返回

pandas.DataFrame
索引为 (order_book_id, datetime)。
包含以下数据列：

- info_date : pandas.Timestamp, 公告发布日

- stock : float, 股票占净资产比例

- bond : float, 债券占净资产比例（由于债券通过质押式回购进行融资杠杆交易的存在，债券占比数值可能超过 100%）

- cash : float, 现金占净资产比例

- other : float, 其他资产占净资产比例

- nav : float, 基金净资产（单位：元）（该字段即将被废弃，被 net_asset 替代）

- net_asset : float, 基金净资产（单位：元）

- total_asset : float, 基金总资产（单位：元）

- net_asset： : float, 基金净资产（单位：元）

## 示例

```pycon
>>> fund.get_asset_allocation('000058',date='20201231')
              info_date   stock     bond   fund cash other nav net_asset total_asset
order_book_id datetime
000058       2020-12-31 2021-01-22 0.311344 0.6614 NaN 0.013306 0.015539 6.928471e+08 6.928471e+08 693971161.4
```
