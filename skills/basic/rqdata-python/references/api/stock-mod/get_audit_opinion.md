# get_audit_opinion

<a id="rqdata-API-get-audit-opinion"></a>
<a id="rqdata-API-get-audit-opinion-params"></a>
<a id="rqdata-API-get-audit-opinion-type"></a>
<a id="rqdata-API-get-audit-opinion-return"></a>
<a id="rqdata-API-get-audit-opinion-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/stock_status.py` 中的 `get_audit_opinion`（第 1363 行）。

```python
get_audit_opinion(order_book_ids, start_quarter, end_quarter, date=None, type=None, opinion_types=None, market='cn')
```

获取财务报告审计意见

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码

**`start_quarter`** — `str`

财报回溯查询的起始报告期，例如'2015q2'代表 2015 年半年报

**`end_quarter`** — `str`

财报回溯查询的截止报告期，例如'2015q4'代表 2015 年年报，该参数必填。

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询日期，默认查询日期为当前最新日期

**`type`** — `str, optional`

需要返回的审计报告类型, 可选值包括 financial_statements, internal_control

**`opinion_types`** — `str | list[str], optional`

需要返回的审计意见类型，可选：

- unqualified : 无保留

- unqualified_with_explanation : 无保留带解释性说明

- qualified : 保留意见

- disclaimer : 拒绝/无法表示意见

- adverse : 否定意见

- unaudited : 未经审计

- qualified_with_explanation : 保留带解释性说明

- uncertainty_audit : 经审计(不确定具体意见类型)

- material_uncertainty : 无保留带持续经营重大不确定性


**`market`** — `str, optional`

市场，默认'cn'为中国内地市场

## 返回

pandas.DataFrame
索引为 (order_book_id, quarter)。
索引项说明：quarter（str, 报告期）。

- info_date : pandas.Timestamp, 公告发布日

- audit_agency : str, 会计师事务所

- opinion_type : str, 审计意见类型

## 示例

```pycon
>>> rqdatac.get_audit_opinion('000001.XSHE', start_quarter='2023q4', end_quarter='2023q4')
                             audit_agency                  type  info_date opinion_type      rice_create_tm
order_book_id quarter
000001.XSHE   2023q4   安永华明会计师事务所(特殊普通合伙)      internal_control 2024-03-15  unqualified 2024-03-15 19:00:08
              2023q4   安永华明会计师事务所(特殊普通合伙)  financial_statements 2024-03-15  unqualified 2024-03-15 07:00:17
...
```
