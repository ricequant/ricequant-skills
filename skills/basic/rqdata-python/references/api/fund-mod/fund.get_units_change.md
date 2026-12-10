# fund.get_units_change

<a id="rqdata-API-fund-get_units_change"></a>
<a id="rqdata-API-fund-get_units_change-params"></a>
<a id="rqdata-API-fund-get_units_change-return"></a>
<a id="rqdata-API-fund-get_units_change-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_units_change`（第 917 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_units_change(order_book_ids, date=None, market='cn')
```

获取基金份额变动信息

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询日期，回溯获取距离指定日期最近的数据。如不指定日期，则获取所有日期的数据

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pandas.DataFrame
索引为 (order_book_id, datetime)。
包含以下数据列：

- subscribe_units : float, 期间申购（单位：份）

- redeem_units : float, 期间赎回（单位：份）

- info_date : pandas.Timestamp, 公告日期

- units : float, 期末总份额（单位：份）

- net_asset : float, 期末总净资产值(单位：元)

## 示例

```pycon
>>> fund.get_units_change('001554')
                      subscribe_units  redeem_units  info_date        units    net_asset
order_book_id datetime
001554        2015-06-30              NaN           NaN        NaT          NaN   5000049.32
              2015-09-30      71408891.69   37755554.39 2015-10-24  38653337.30  27630465.58
...
```
