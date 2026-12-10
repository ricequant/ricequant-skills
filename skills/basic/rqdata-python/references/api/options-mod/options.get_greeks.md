# options.get_greeks

<a id="rqdata-API-options-get_greeks"></a>
<a id="rqdata-API-options-get_greeks-params"></a>
<a id="rqdata-API-options-get_greeks-return"></a>
<a id="rqdata-API-options-get_greeks-example"></a>

模块：期权。来源：`rqdatac/services/options.py` 中的 `get_greeks`（第 82 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [期权口径](../../options-conventions.md)

```python
options.get_greeks(order_book_ids, start_date=None, end_date=None, fields=None, model='implied_forward', price_type='close', frequency='1d', market='cn')
```

获取期权风险指标 （基于 BS 模型计算）

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

查询的开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询的结束日期，默认为当天

**`fields`** — `str | list[str], optional`

查询字段

- 'iv': 从场内期权价格反推对应的标的物收益波动率

- 'delta': 期权价格对于标的物价格变化的一阶敏感度

- 'gamma': 期权价格对于标的物价格变化的二阶敏感度

- 'vega': 期权价格对于隐含波动率的一阶敏感度

- 'theta': 期权价格对于合约待偿期变化的一阶敏感度，为每日历年的 Theta

- 'rho': 期权价格对于无风险利率变化的一阶敏感度

**`model`** — `str, optional`

计算方法,默认为 'implied_forward'。
针对 BS 模型中的标的物远期利率，提供两种计算方法：
last - 以国债同期限收益率作为无风险利率，标的物分红定为 0 计算远期利率；
implied_forward - 基于期权的风险平价关系（put-call parity），推算市场数据隐含的标的物远期利率

**`price_type`** — `str, optional`

计算使用价格，默认为'close' 。
close - 使用期权收盘价计算衍生指标。
settlement - 使用期权结算价计算衍生指标

**`frequency`** — `str, optional`

数据的频率。 默认为'1d'。
1m - 分钟级别（仅支持股指期货,且 price_type 需为'close'）
1d - 日级别

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pandas.DataFrame
返回包含以下字段的 DataFrame：

- iv : float

- delta : float

- gamma : float

- vega : float

- theta : float

- rho : float

## 示例

查询一个期权的风险指标

```pycon
>>> options.get_greeks('10001739','20190601','20190605',fields=None,model='implied_forward')
                                  iv     delta     gamma      vega     theta       rho
order_book_id trading_date
10001739      2019-06-03    0.220510 -0.754164  2.076502  0.216619 -0.387216 -0.138543
              2019-06-04    0.231736 -0.778680  1.918539  0.198550 -0.357089 -0.136513
              2019-06-05    0.228281 -0.792963  1.920322  0.186324 -0.321590 -0.132373
```

查询 IO 期权的分钟级别风险指标

```pycon
>>> options.get_greeks('IO2412C2800',20240401,20240506,frequency='1m')
                                             iv     delta     gamma        vega      theta          rho
order_book_id datetime
IO2412C2800   2024-04-01 09:31:00  1.304169e-01  0.980268  0.000121  144.678177  58.190402 -2002.412297
              2024-04-01 09:32:00  1.248750e-01  0.984059  0.000106  120.727735  65.303168 -2014.764372
              2024-04-01 09:33:00  1.206514e-01  0.986700  0.000093  103.369229  70.040171 -2023.243489
              2024-04-01 09:34:00  1.197785e-01  0.987217  0.000091   99.896613  70.949117 -2024.893811
              2024-04-01 09:35:00  7.200824e-08  1.000000  0.000000    0.000000  79.922641 -2058.613823
...                                         ...       ...       ...         ...        ...          ...
              2024-05-06 14:56:00  2.859633e-08  1.000000  0.000000    0.000000  30.778390 -1761.009874
              2024-05-06 14:57:00  1.491064e-08  1.000000  0.000000    0.000000  31.170894 -1761.161984
              2024-05-06 14:58:00  6.724471e-08  1.000000  0.000000    0.000000  31.407937 -1761.253841
              2024-05-06 14:59:00  6.724471e-08  1.000000  0.000000    0.000000  31.407937 -1761.253841
              2024-05-06 15:00:00  2.208110e-08  1.000000  0.000000    0.000000  29.153061 -1760.379859
[5040 rows x 6 columns]
```
