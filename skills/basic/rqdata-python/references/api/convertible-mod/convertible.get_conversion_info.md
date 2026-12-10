# convertible.get_conversion_info

<a id="rqdata-API-convertible-get_conversion_info"></a>
<a id="rqdata-API-convertible-get_conversion_info-params"></a>
<a id="rqdata-API-convertible-get_conversion_info-return"></a>
<a id="rqdata-API-convertible-get_conversion_info-example"></a>

模块：可转债。来源：`rqdatac/services/convertible.py` 中的 `get_conversion_info`（第 578 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
convertible.get_conversion_info(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取可转债合约一段时期的转股规模变动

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

- total_amount_converted : int - 累计转债已经转为股票的金额（元），累计每次转股金额

- total_shares_converted : float - 累计转股数

- remaining_amount : int - 尚未转股的转债金额（元）

- amount_converted : int - 本期转债已转为股票的金额（元）, 近似本期转股价与转股数乘积取值

- shares_converted : int - 本期转股股数

- end_date : pd.Timestamp - 截止日期

- conversion_price : float - 本次转股价

## 示例

获取 110044.XSHG 的转股规模变动情况：

```pycon
>>> convertible.get_conversion_info('110044.XSHG')
                      amount_converted  conversion_price  end_date  remaining_amount  shares_converted  total_amount_converted  total_shares_converted
order_book_id  info_date
110044.XSHG  2019-01-04  455562.48                     6.91  2019-01-03  7.995444e+08             65928.0    4.555625e+05           65928.0
             2019-01-07  683792.87                     6.91  2019-01-04  7.988606e+08             98957.0    1.139355e+06           164885.0
             2019-01-08  86068043.98                     6.91  2019-01-07  7.127926e+08             12455578.0  8.720740e+07           12620463.0
...
```
