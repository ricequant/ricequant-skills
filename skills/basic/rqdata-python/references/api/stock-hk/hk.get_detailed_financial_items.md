# hk.get_detailed_financial_items

<a id="rqdata-API-hk_get_detailed_financial_items"></a>
<a id="rqdata-API-hk_get_detailed_financial_items-params"></a>
<a id="rqdata-API-hk_get_detailed_financial_items-return"></a>
<a id="rqdata-API-hk_get_detailed_financial_items-example"></a>

模块：港股。来源：`rqdatac_hk/api.py` 中的 `get_detailed_financial_items`（第 29 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [财务指标口径](../../financial-conventions.md)

Python 使用本接口需安装 `rqdatac_hk` 扩展包。CLI 无需安装此 Python 扩展。

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
hk.get_detailed_financial_items(order_book_ids, fields, start_quarter, end_quarter, date=None, statements='latest', market='hk')
```

查询财务细分项目(point-in-time 形式)

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id 或 order_book_id list。

**`fields`** — `str | list[str]`

需显式传入的财务字段，可为单个字段名或字段列表。

**`start_quarter`** — `str`

财报回溯查询的起始报告期，例如 '2015q2' 代表 2015 年半年报。

**`end_quarter`** — `str`

财报回溯查询的截止报告期，例如 '2015q4' 代表 2015 年年报。

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询时点，默认 None，使用当天日期。

**`statements`** — `str, optional`

基于查询日期，返回某一个报告期的所有记录或最新一条记录，statements 为 all 时返回所有记录，latest 时返回最新一条记录，默认为 latest。

**`market`** — `str, optional`

市场代码，默认为 'hk'，仅支持香港市场。

## 返回

pandas.DataFrame | None
索引项说明：quarter（str, 报告期）。
无数据时返回 None；否则以 (order_book_id, quarter) 为多层索引，包含以下数据列：

- info_date : pandas.Timestamp, 公告发布日

- field : str, 当前细分项目所属的财务字段

- if_adjusted : int, 是否为非当期财报数据，0 代表当期，1 代表非当期

- fiscal_year : pandas.Timestamp, 财政年度

- standard : str, 会计准则

- relationship : int, 运算符号，0 表示不参与计算，1 为正号，-1 为负号

- subject : str, 细分项目名称（财报原字段名）

- amount : float, 未做港币汇率转换的原始值

- currency : str, 货币单位

- rice_create_tm : pandas.Timestamp, 米筐入库时间

## 示例

查询 02318.XHKG 的财务细分项目，展示前两条记录：

```pycon
>>> rqdatac.hk.get_detailed_financial_items(
...     '02318.XHKG',
...     fields=['other_operating_expense_items'],
...     start_quarter='2023q1',
...     end_quarter='2023q2',
... )
                       if_adjusted        amount      standard  ... currency   subject      rice_create_tm
order_book_id quarter                                           ...
02318.XHKG    2023q1             1 -4.600000e+07  非中国会计准则_保险公司  ...     人民币元   提取保费准备金 2025-06-04 13:16:55
              2023q1             1 -2.634700e+10  非中国会计准则_保险公司  ...     人民币元  银行业务利息支出 2025-06-04 13:16:55
...
```
