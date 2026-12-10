# fund.get_bond_structure

<a id="rqdata-API-fund-get_bond_structure"></a>
<a id="rqdata-API-fund-get_bond_structure-params"></a>
<a id="rqdata-API-fund-get_bond_structure-return"></a>
<a id="rqdata-API-fund-get_bond_structure-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_bond_stru`（第 1618 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_bond_structure(order_book_ids, date=None, market='cn')
```

获取基金持仓中债券组合结构信息

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询日期，回溯获取距离指定日期最近的债券组合结构数据。如不指定日期，则获取所有日期的债券组合结构数据

**`market`** — `str, optional`

指定市场，目前仅有中国市场('cn')的基金数据

## 返回

pandas.DataFrame
包含以下字段：

- order_book_id : str, 基金合约代码

- date : pandas.Timestamp, 持仓披露日期

- bond_type : str, 债券种类：国债 - `government`，金融债券 - `financial`，企业债券 - `corporate`，可转换债券 - `convertible`，央行票据 - `bank_notes`，短期融资券 - `short_financing`，中期票据 - `medium_notes`，同业存单 - `ncd`，中小企业私募债 - `s_m_private`，地方政府债券 - `local_government`，其他债券 - `other_bond`

- weight_nv : float, 持仓占资产净值百分比

- weight_bond_mv : float, 持仓占债券组合市值百分比

- market_value : float, 持仓市值（单位：元）

## 示例

```pycon
>>> fund.get_bond_structure(['000014','000005'],20200630)
                         bond_type  weight_nv  weight_bond_mv  market_value
order_book_id date
000005        2020-06-30     financial     0.2370        0.183999   13469400.00
              2020-06-30   convertible     0.0347        0.026921    1970729.00
...
```
