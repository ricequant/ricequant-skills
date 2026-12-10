# consensus.get_factor

<a id="consensus-API-get_factor"></a>
<a id="consensus-API-get_factor-params"></a>
<a id="consensus-API-get_factor-return"></a>
<a id="consensus-API-get_factor-example"></a>

模块：一致预期、新闻与 ESG。来源：`rqdatac/services/consensus.py` 中的 `get_factor`（第 1228 行）。

```python
consensus.get_factor(order_book_ids, factors, start_date=None, end_date=None)
```

查询个股一致预期因子库数据，包含情绪因子、基础财务因子、成长因子与估值因子等

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`factors`** — `str | list[str]`

因子字段，可选字段可点击 https://assets.ricequant.com/vendor/rqdata/一致预期因子.xlsx 下载

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

起始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

## 返回

pandas.DataFrame

## 示例

```pycon
>>> rqdatac.consensus.get_factor('000001.XSHE',factors='ASSET_T',start_date=20230701,end_date=20230707)
```

ASSET_T
order_book_id date
000001.XSHE   2023-07-03  4.346800e+11
              2023-07-04  4.346800e+11
              2023-07-05  4.346800e+11
              2023-07-06  4.346800e+11
              2023-07-07  4.346800e+11
