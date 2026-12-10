# options.get_indicators

<a id="rqdata-API-options-get_indicators"></a>
<a id="rqdata-API-options-get_indicators-params"></a>
<a id="rqdata-API-options-get_indicators-return"></a>
<a id="test-tip"></a>
<a id="rqdata-API-options-get_indicators-example"></a>

模块：期权。来源：`rqdatac/services/options.py` 中的 `get_indicators`（第 600 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [期权口径](../../options-conventions.md)

```python
options.get_indicators(underlying_symbols, maturity, start_date=None, end_date=None, fields=None, market='cn')
```

获取期权衍生指标

## 参数

**`underlying_symbols`** — `str | list[str]`

期权标的代码，例 'CU'

**`maturity`** — `str | int`

到期月份，例 2503 代表期权 25 年 3 月到期

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，start_date ,end_date 不传参数时默认返回最近三个月的数据

**`fields`** — `str | list[str], optional`

查询字段，可选字段见下方返回，默认返回所有字段

- 'AM_PCR': 成交额 PCR (每日看跌期权成交额 / 每日看涨期权成交额)

- 'OI_PCR': 持仓量 PCR (每日看跌期权持仓量 / 每日看涨期权持仓量)

- 'VL_PCR': 成交量 PCR (每日看跌期权成交量 / 每日看涨期权成交量)

- 'skew': 期权偏度 ((( delta 为 0.25 的认购合约 IV ) - ( delta 为 -0.25 的认沽合约 IV )) / ( delta 为 -0.25 的认沽合约 IV ))

- 'iv_025_dela': 0.25delta 隐含波动率

- 'iv_minus_025_dela': -0.25delta 隐含波动率

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pandas.DataFrame
索引为 (underlying_symbol, date)。
返回包含以下字段的 DataFrame：

- AM_PCR : float, 成交额 PCR

- OI_PCR : float, 持仓量 PCR

- VL_PCR : float, 成交量 PCR

- skew : float, 期权偏度

- iv_025_dela: float, 0.25delta 隐含波动率

- iv_minus_025_dela: float, -0.25delta 隐含波动率

## 示例

查询 2502 到期的 50ETF 期权在 20250101-20250103 之间的衍生指标

```pycon
>>> options.get_indicators('510050.XSHG','2502','20250101', '20250103')
                        AM_PCR   OI_PCR  VL_PCR  skew  iv_025_dela  iv_minus_025_dela
underlying_symbol   date
510050.XSHG  2025-01-02  1.132778  0.919209  1.036258  0.061745  0.203776  0.191926
              2025-01-03  1.171061  0.961585  0.920874  0.01549  0.195894  0.192906
```

查询 2502 到期的 CU 期权在 20250101-20250103 之间的成交量 PCR 和 skew

```pycon
>>> options.get_indicators('CU','2502','20250101', '20250103',fields=['VL_PCR','skew'])
                VL_PCR skew
underlying_symbol date
CU 2025-01-02 1.231409 -0.066800
      2025-01-03 1.224983 -0.056944
```
