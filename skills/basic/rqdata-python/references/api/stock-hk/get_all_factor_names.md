# get_all_factor_names

<a id="rqdata-API-get_all_factor_names_hk"></a>
<a id="rqdata-API-get_all_factor_names_hk-params"></a>
<a id="rqdata-API-get_all_factor_names_hk-return"></a>
<a id="rqdata-API-get_all_factor_names_hk-example"></a>

模块：港股。来源：`rqdatac/services/factor.py` 中的 `get_all_factor_names`（第 58 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [财务指标口径](../../financial-conventions.md) · [宏观与财务因子清单](../../factors/index.md)

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
get_all_factor_names(type=None, market='cn')
```

获取因子字段列表

默认返回全部因子，可选择返回不同类型的所有因子字段名称列表。

## 参数

**`type`** — `str, optional`

默认返回所有因子
'income_statement'：利润表
'balance_sheet'：资产负债表
'cash_flow_statement'：现金流量表
'eod_indicator'：估值有关指标
'operational_indicator'：经营衍生指标表
'cash_flow_indicator'：现金流衍生指标
'financial_indicator'：财务衍生指标
'growth_indicator'：增长衍生指标
'alpha101'：alpha101 因子
'alpha191'：Alpha191 因子
'fama_french_indicator'：Fama–French 三因子指标，含 ff3_beta_mkt、ff3_beta_smb、ff3_beta_hml；
       分别为市场、规模、价值因子的个股回归暴露，采用60个交易日滚动回归，非因子收益率
'moving_average_indicator'：均线类指标
'obos_indicator'：超买超卖指标
'energy_indicator'：能量指标

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；'hk' - 香港市场

## 返回

list

## 示例

获取超买超卖指标 因子

```pycon
>>> rqdatac.get_all_factor_names(type='obos_indicator')
['OBOS', 'KDJ_K', 'KDJ_D', 'KDJ_J', 'RSI6', 'WR', 'LWR1', 'BIAS5', 'BIAS36', 'ACCER', 'CYF', 'SWL', 'ADTM', 'TR', 'DKX', 'TAPI', 'OSC', 'CCI', 'ROC', 'MFI', 'MTM', 'MARSI6', 'SKD_K', 'UDL', 'DI1', 'RSI10', 'LWR2', 'BIAS10', 'BIAS612', 'SWS', 'MAADTM', 'ATR', 'MADKX', 'MATAPI', 'MAMTM', 'MARSI10', 'SKD_D', 'MAUDL', 'DI2', 'BIAS20', 'MABIAS', 'ADX', 'ADXR']
```
