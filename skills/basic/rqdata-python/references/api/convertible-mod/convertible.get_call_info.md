# convertible.get_call_info

<a id="rqdata-API-convertible-get_call_info"></a>
<a id="rqdata-API-convertible-get_call_info-params"></a>
<a id="rqdata-API-convertible-get_call_info-return"></a>
<a id="rqdata-API-convertible-get_call_info-example"></a>

模块：可转债。来源：`rqdatac/services/convertible.py` 中的 `get_call_info`（第 426 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
convertible.get_call_info(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取可转债合约一段时期的强制赎回信息

## 参数

**`order_book_ids`** — `str | list[str]`

可转债合约代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

开始日期，默认为初始的信息发布日

**`end_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

结束日期，默认为当前日期

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pd.DataFrame
索引为 (order_book_id, info_date)。

包含以下字段：

- exercise_price : float - 行权价格

- interest_included : int - 0 对应不包含，1 对应包含。Null 对应不明确

- interest_amount : float - 应计利息

- exercise_date : pd.Timestamp - 行权日

- call_amount : int - 赎回债券票面金额

- record_date : pd.Timestamp - 理论登记日，不跳过假日

## 示例

获取 110020.XSHG 的强赎情况

```pycon
>>> convertible.get_call_info('110020.XSHG')
                      call_amount  exercise_date  exercise_price  interest_amount  interest_included  record_date
order_book_id  info_date
110020.XSHG   2015-01-22    8111000.0      2015-03-11     104.0                1.6                     1    2015-03-10
```
