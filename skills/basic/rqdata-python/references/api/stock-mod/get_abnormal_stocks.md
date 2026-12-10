# get_abnormal_stocks

<a id="rqdata-API-get_abnormal_stocks"></a>
<a id="rqdata-API-get_abnormal_stocks-params"></a>
<a id="rqdata-API-get_abnormal_stocks-return"></a>
<a id="rqdata-API-get_abnormal_stocks-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/market_data.py` 中的 `get_abnormal_stocks`（第 945 行）。

```python
get_abnormal_stocks(start_date=None, end_date=None, types=None, market='cn')
```

获取龙虎榜每日明细数据

## 参数

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，默认为去年当日

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，默认为去年当日

**`types`** — `str, optional`

异动类型。具体类型及描述见异动类型代码及其对应原因
默认返回全部

**`market`** — `str, optional`

默认是中国市场('cn')，目前仅支持中国市场

## 返回

pandas.DataFrame
索引为 (order_book_id, date)。
包含以下数据列：

- type : str, 异动类型

- abnormal_s_date : pandas.Timestamp, 异动起始日期

- abnormal_e_date : pandas.Timestamp, 异动截至日期

- volume : float, 成交量

- total_turnover : float, 成交额

- change_rate : float, 涨跌幅

- turnover_rate : float, 换手率

- amplitude : float, 振幅

- deviation : float, 涨跌幅偏离值

- reason : str, 异动类型名称，即上榜原因

## 示例

获取某一天的龙虎榜数据

```pycon
>>> rqdatac.get_abnormal_stocks(20240606,20240606)
                         type abnormal_s_date abnormal_e_date       volume  total_turnover  change_rate  turnover_rate  amplitude  deviation                 reason
order_book_id date
000037.XSHE   2024-06-06  U01      2024-06-06      2024-06-06  60760000.00    6.371700e+08          NaN            NaN        NaN     0.1168              日涨幅偏离值达7%
002579.XSHE   2024-06-06  U01      2024-06-06      2024-06-06  42820000.00    3.247400e+08          NaN            NaN        NaN     0.1168              日涨幅偏离值达7%
```
