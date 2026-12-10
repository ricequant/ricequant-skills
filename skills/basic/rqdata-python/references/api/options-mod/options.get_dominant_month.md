# options.get_dominant_month

<a id="rqdata-API-options-get_dominant_month"></a>
<a id="rqdata-API-options-get_dominant_month-params"></a>
<a id="rqdata-API-options-get_dominant_month-return"></a>
<a id="rqdata-API-options-get_dominant_month-example"></a>

模块：期权。来源：`rqdatac/services/options.py` 中的 `get_dominant_month`（第 427 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [期权口径](../../options-conventions.md)

```python
options.get_dominant_month(underlying_symbol, start_date=None, end_date=None, rule=0, rank=1, market='cn')
```

获取期权主力月份

获取商品期权一段时间的主力月份列表。(目前仅支持商品期权)
当同品种其他月份的持仓量与成交量在收盘后超过当前主力月份时，从第二个交易日开始进行主力月份的切换。日内不会进行主力月份的切换。

## 参数

**`underlying_symbol`** — `str | list[str]`

期权标的代码，例'CU'

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，start_date ,end_date 不传参数时默认返回所有数据

**`rule`** — `int, optional`

默认 rule=0，每个月份只能做一次主力月份，不会重复出现。
当 rule=1 时，主力月份的选取只考虑持仓量与成交量条件。

**`rank`** — `int, optional`

默认 rank=1。
1-主力月份，2-次主力月份

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pandas.Series
主力月份列表

## 示例

查询 CU 期权 2023-07-01 到 2023-07-26 之间的主力月份数据

```pycon
>>> options.get_dominant_month('CU',20230701,20230726)
date
20230703    CU2308
20230704    CU2308
20230705    CU2308
20230706    CU2308
20230707    CU2308
20230710    CU2308
20230711    CU2308
20230712    CU2308
20230713    CU2308
20230714    CU2308
20230717    CU2308
20230718    CU2308
20230719    CU2308
20230720    CU2308
20230721    CU2308
20230724    CU2308
20230725    CU2308
20230726    CU2308
Name: dominant, dtype: object
```
