# fund.get_transaction_status

<a id="rqdata-API-fund-get_transaction_status"></a>
<a id="rqdata-API-fund-get_transaction_status-params"></a>
<a id="rqdata-API-fund-get_transaction_status-return"></a>
<a id="rqdata-API-fund-get_transaction_status-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_transaction_status`（第 2585 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_transaction_status(order_book_ids, start_date=None, end_date=None, fields=None, investor='institution', market='cn')
```

获取基金申购赎回相关信息

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询的开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询的结束日期，start_date ,end_date 不传参数时默认返回所有数据

**`fields`** — `str | list[str], optional`

查询字段，可选字段见下方返回，默认返回所有字段

**`investor`** — `str, optional`

默认为 institution；institution - 机构 , retail - 个人

**`market`** — `str, optional`

指定市场，目前仅有中国市场('cn')的基金数据

## 返回

pandas.DataFrame
包含以下字段：

- subscribe_status : str, 申购状态。开放 - `Open`, 暂停 - `Suspended`, 限制大额申购 - `Limited`, 封闭期 - `Close`

- redeem_status : str, 赎回状态。开放 - `Open`, 暂停 - `Suspended`, 限制大额赎回 - `Limited`, 封闭期 - `Close`

- issue_status : str, 募集状态。募集中 - `Open`, 非募集期 - `Close`

- subscribe_upper_limit : float, 申购上限（金额）

- subscribe_lower_limit : float, 申购下限（金额）

- redeem_lower_limit : float, 赎回下限（份额）

- redeem_upper_limit : float, 赎回上限（份额），仅支持 ETF

## 示例

获取个人申赎状态及相关信息

```pycon
>>> fund.get_transaction_status('040001',start_date='2020-11-01',end_date='2020-11-10',investor='retail')
                     subscribe_status redeem_status issue_status subscribe_upper_limit subscribe_lower_limit redeem_lower_limit
order_book_id datetime
040001        2020-11-01             Open          Open        Close                  None                     1                  1
              2020-11-02             Open          Open        Close                  None                     1                  1
...
```

获取机构申赎状态及相关信息

```pycon
>>> fund.get_transaction_status('040001',start_date='2020-01-15',end_date='2020-01-25',investor='institution')
                     subscribe_status redeem_status issue_status subscribe_upper_limit subscribe_lower_limit redeem_lower_limit
order_book_id datetime
040001        2020-01-15             Open          Open        Close                  None                     1                  1
              2020-01-16          Limited          Open        Close                 1e+06                     1                  1
...
```
