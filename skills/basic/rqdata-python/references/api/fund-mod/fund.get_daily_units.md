# fund.get_daily_units

<a id="rqdata-API-fund-get_daily_units"></a>
<a id="rqdata-API-fund-get_daily_units-params"></a>
<a id="rqdata-API-fund-get_daily_units-return"></a>
<a id="rqdata-API-fund-get_daily_units-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_daily_units`（第 962 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_daily_units(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取基金份额信息

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`market`** — `str, optional`

默认是中国内地市场('cn') 。

## 返回

pandas.DataFrame
包含以下字段：

- units : float, 期末总份额（单位：份）

- size : float, 基金份额乘以当日单位净值计算的净资产规模（单位：元）

## 示例

```pycon
>>> fund.get_daily_units('159621', 20221101, 20221130)
                                units          size
order_book_id datetime
159621        2022-11-01  197434717.0  1.794879e+08
              2022-11-02  194434717.0  1.787049e+08
...
```
