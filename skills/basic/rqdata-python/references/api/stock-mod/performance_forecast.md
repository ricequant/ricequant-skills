# performance_forecast

<a id="rqdata-API-performance_forecast"></a>
<a id="rqdata-API-performance_forecast-params"></a>
<a id="rqdata-API-performance_forecast-return"></a>
<a id="rqdata-API-performance_forecast-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/financial.py` 中的 `performance_forecast`（第 344 行）。

相关资料：[财务指标口径](../../financial-conventions.md)

```python
performance_forecast(order_book_ids, info_date=None, end_date=None, fields=None, market='cn')
```

查询业绩预告数据

默认返回给定的 order_book_ids 当前最近一期的业绩预告数据。
业绩预告主要用来调取公司对即将到来的财务季度的业绩预期的信息。有时同一个财务季度会有多条记录，分别是季度预期和累计预期（即本年至今）。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list。

**`info_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

公告日期。如果不填(info_date 和 end_date 都为空)，则返回当前日期的最新发布的业绩预告。如果填写，则从 info_date 当天或者之前最新的报告开始抓取。注：info_date 优先级高于 end_date

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

对应财务预告期末日期，如'20150331'。

**`fields`** — `str | list[str], optional`

抓取对应有效字段返回。默认返回所有字段。具体业绩预告字段见下方

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame

## 示例

获取单只股票过去一个报告期的预告数据

```pycon
>>> performance_forecast('000001.XSHE')
    info_date  end_date  forecast_type  forecast_description  forecast_growth_rate_floor  forecast_growth_rate_ceiling  forecast_earning_floor  forecast_earning_ceiling  forecast_np_floor  forecast_np_ceiling  forecast_eps_floor  forecast_eps_ceiling  net_profit_yoy_const_forecast
0  2016-01-21  2015-12-31  预增          累计利润              5.0                      15.0                          NaN                  NaN                      2.079206e+10      2.277225e+10          1.48              1.62                  16.0
```

获取多只股票过去一个报告期指定字段的预告数据

```pycon
>>> performance_forecast(['000001.XSHE','000006.XSHE'],fields=['forecast_description','forecast_earning_floor'])
        info_date end_date forecast_description forecast_earning_floor
order_book_id
000001.XSHE 2016-01-21 2015-12-31 累计利润         NaN
000006.XSHE 2020-04-09 2020-12-31 累计收入         NaN
```
