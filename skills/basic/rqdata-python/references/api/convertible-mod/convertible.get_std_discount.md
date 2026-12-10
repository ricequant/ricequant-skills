# convertible.get_std_discount

<a id="rqdata-API-convertible-get_std_discount"></a>
<a id="rqdata-API-convertible-get_std_discount-params"></a>
<a id="rqdata-API-convertible-get_std_discount-return"></a>
<a id="rqdata-API-convertible-get_std_discount-example"></a>

模块：可转债。来源：`rqdatac/services/convertible.py` 中的 `get_std_discount`（第 1291 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
convertible.get_std_discount(order_book_ids, start_date=None, end_date=None, market='cn')
```

查询可转债标准劵折算率

## 参数

**`order_book_ids`** — `str | list[str]`

可转债合约代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

开始日期，默认为当前交易日

**`end_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

结束日期，默认为当前交易日

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pd.DataFrame
包含以下字段的DataFrame：

- discount_factor : float - 标准券折算率(每百元面值折算成标准券所乘的系数)

## 示例

获取指定可转债 id 的标准劵折算率

```pycon
>>> convertible.get_std_discount('110059.XSHG', start_date=20240615, end_date=20240621)
                            discount_factor
order_book_id     date
110059.XSHG       2024-06-17     0.73
                  2024-06-18     0.73
                  2024-06-19     0.73
                  2024-06-20     0.73
                  2024-06-21     0.73
```
