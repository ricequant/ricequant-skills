# convertible.get_put_info

<a id="rqdata-API-convertible-get_put_info"></a>
<a id="rqdata-API-convertible-get_put_info-params"></a>
<a id="rqdata-API-convertible-get_put_info-return"></a>
<a id="rqdata-API-convertible-get_put_info-example"></a>

模块：可转债。来源：`rqdatac/services/convertible.py` 中的 `get_put_info`（第 476 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
convertible.get_put_info(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取可转债合约一段时期的持有人回售信息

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

- enrollment_start_date : pd.Timestamp - 回售登记开始日期

- enrollment_end_date : pd.Timestamp - 回售登记结束日期

- payment_date : pd.Timestamp - 资金到账日

- put_amount : int - 回售债券票面金额

- put_code : str - 回售代码

## 示例

获取 132002.XSHG 的回售情况：

```pycon
>>> convertible.get_put_info('132002.XSHG')
                     enrollment_end_date  enrollment_start_date  exercise_price  interest_amount  interest_included  payment_date  put_amount    put_code
order_book_id  info_date
132002.XSHG  2018-06-25            2018-07-06    2018-07-02                      107.0  0.08                           1      2018-07-11  1.154681e+09  182187
              2018-07-16            2018-07-20    2018-07-16                      107.0  0.12                           1      2018-07-25  5.166000e+06  182152
              2018-07-24            2018-08-03    2018-07-30                      107.0  0.16                           1      2018-08-08  6.792000e+06  182153
...
```
