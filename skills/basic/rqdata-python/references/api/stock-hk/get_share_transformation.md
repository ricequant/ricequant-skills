# get_share_transformation

<a id="rqdata-API-get_share_transformation"></a>
<a id="rqdata-API-get_share_transformation-params"></a>
<a id="rqdata-API-get_share_transformation-return"></a>
<a id="rqdata-API-get_share_transformation-example"></a>

模块：港股。来源：`rqdatac/services/basic.py` 中的 `get_share_transformation`（第 2661 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
get_share_transformation(predecessor=None, market='cn')
```

查询股票因代码变更或并购等情况更换了股票代码的信息

## 参数

**`predecessor`** — `str, optional`

合约代码(来自交易所或其他平台), 空值返回所有变更过股票代码的股票

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；'hk' - 香港市场

## 返回

pandas.DataFrame
包含以下字段：

- predecessor : str, 历史股票代码

- successor : str, 变更后股票代码

- effective_date : pandas.Timestamp, 变更生效日期

- share_conversion_ratio : float, 股票变更比例

- predecessor_delisted : bool, 变更后旧代码是否退市

- discretionary_execution : bool, 是否有变更自主选择权

- predecessor_delisted_date : pandas.Timestamp, 历史股票代码退市日期

- event : str, 股票代码变更原因

- rice_create_tm : pandas.Timestamp, 米筐入库时间

## 示例

```pycon
>>> get_share_transformation(predecessor="000022.XSHE")
    predecessor  successor    effective_date   share_conversion_ratio  predecessor_delisted  discretionary_execution  predecessor_delisted_date  event
0  000022.XSHE  001872.XSHE  2018-12-26                        1.0      True                     False                 2018-12-26               code_change
```
