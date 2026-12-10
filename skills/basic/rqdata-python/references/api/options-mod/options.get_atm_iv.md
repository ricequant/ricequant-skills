# options.get_atm_iv

<a id="rqdata-API-options-get_atm_iv"></a>
<a id="rqdata-API-options-get_atm_iv-params"></a>
<a id="rqdata-API-options-get_atm_iv-return"></a>
<a id="test-tip"></a>
<a id="rqdata-API-options-get_atm_iv-example"></a>

模块：期权。来源：`rqdatac/services/options.py` 中的 `get_atm_iv`（第 757 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [期权口径](../../options-conventions.md)

```python
options.get_atm_iv(underlying_symbols, maturity, start_date=None, end_date=None, frequency='1d')
```

获取平值期权IV

## 参数

**`underlying_symbols`** — `str | list[str]`

期权标的代码，例 'IO' '510050.XSHG'

**`maturity`** — `str | int`

到期月份，例 2503 代表期权 25 年 3 月到期

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，start_date ,end_date 不传参数时默认返回最近三个月的数据

**`frequency`** — `str, optional`

数据的频率。 默认为'1d'。
1m - 分钟级别
1d - 日级别

## 返回

pandas.Series - 平值期权iv列表
索引为 (underlying_symbol, date)。

- atm_iv : float, 平值iv

## 示例

查询 2312 到期的 上证50ETF/中证500ETF 期权在 20231101-20231103 之间的 日级别 平值期权iv

```pycon
>>> options.get_atm_iv(['510050.XSHG', '510500.XSHG'], '2312', 20231101, 20231103)
underlying_symbol  date
510050.XSHG        2023-11-01    0.155187
                   2023-11-02    0.154095
                   2023-11-03    0.149315
510500.XSHG        2023-11-01    0.145924
                   2023-11-02    0.146514
                   2023-11-03    0.142295
Name: atm_iv, dtype: float64
```

查询 2312 到期的 上证50ETF/中证500ETF 期权在 20231101 的 分钟级别 平值期权iv

```pycon
>>> options.get_atm_iv(['510050.XSHG', '510500.XSHG'], '2312', 20231101, 20231101, '1m')
order_book_id  datetime
510050.XSHG    2023-11-01 09:31:00    0.159023
               2023-11-01 09:32:00    0.160032
               2023-11-01 09:33:00    0.159314
               2023-11-01 09:34:00    0.159802
               2023-11-01 09:35:00    0.159574
                                        ...
510500.XSHG    2023-11-01 14:56:00    0.146373
               2023-11-01 14:57:00    0.145977
               2023-11-01 14:58:00    0.145924
               2023-11-01 14:59:00    0.145924
               2023-11-01 15:00:00    0.145924
Name: atm_iv, Length: 480, dtype: float64
```
