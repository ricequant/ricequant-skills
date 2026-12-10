# get_symbol_change_info

<a id="rqdata-API-get-symbol-change-info"></a>
<a id="rqdata-API-get-symbol-change-info-params"></a>
<a id="rqdata-API-get-symbol-change-info-return"></a>
<a id="rqdata-API-get-symbol-change-info-example"></a>

模块：通用行情、资产与交易日历。来源：`rqdatac/services/stock_status.py` 中的 `get_symbol_change_info`（第 975 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
get_symbol_change_info(order_book_ids, market='cn')
```

获取合约简称变更信息。

## 参数

**`order_book_ids`** — `str | list[str]`

给出单个或多个 order_book_id

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 (order_book_id, change_date)。
索引项说明：change_date（pandas.Timestamp, 简称变更日期）。
包含以下数据列：

- rice_create_tm : pandas.Timestamp, 米筐入库时间

- info_date : pandas.Timestamp, 信息发布日期

- symbol : str, 证券简称

## 示例

```pycon
>>> rqdatac.get_symbol_change_info('000001.XSHE')
                           info_date symbol      rice_create_tm
order_book_id change_date
000001.XSHE   1991-04-03  1991-04-03   深发展A 2022-06-01 09:41:23
              2006-10-09  2006-09-28  S深发展A 2022-06-01 09:41:23
...
```
