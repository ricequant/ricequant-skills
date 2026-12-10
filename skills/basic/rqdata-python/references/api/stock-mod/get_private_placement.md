# get_private_placement

<a id="rqdata-API-get_private_placement"></a>
<a id="rqdata-API-get_private_placement-params"></a>
<a id="rqdata-API-get_private_placement-return"></a>
<a id="rqdata-API-get_private_placement-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/basic.py` 中的 `get_private_placement`（第 2586 行）。

```python
get_private_placement(order_book_ids, start_date=None, end_date=None, progress='complete', issue_type='private', market='cn')
```

获取股票在一段时间内的定向增发信息（包含起止日期，以公告发布日为查询基准）。如未指定日期，则默认所有。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，默认为None

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，默认为None

**`progress`** — `str, optional`

是否已完成定增，默认为complete。可选参数["complete", "incomplete", "all"]

**`issue_type`** — `str, optional`

默认为 private。可选参数["private", "public", "all"]

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame | None
以 (order_book_id, initial_info_date) 为索引；initial_info_date 为公告发布日，类型为 pandas.Timestamp。
无数据时返回 None。包含以下数据列：

- issue_type : str, 发行方式。取值为“非公开发行”“公开发行”“非公开发行配套融资”。

- progress : str, 当前实施进度。取值为“董事会预案”“股东大会通过”“国资委通过”“发审委通过”
  “证监会通过”“实施中”“实施完成”“国资委否决”“股东大会否决”“证监会否决”“发审委否决”
  “延期实施”“停止实施”“暂缓发行”。

- listed_date : str, 增发股份上市日期，格式为 YYYY-MM-DD。

- issued_shares : float, 发行股数，单位为股。

- issue_price : float, 每股发行价格。

- csrc_approval_date : str, 证监会批准日期，格式为 YYYY-MM-DD。

- rice_create_tm : pandas.Timestamp, 米筐入库时间。

## 示例

```pycon
>>> rqdatac.get_private_placement('000001.XSHE')
                                issue_type progress listed_date  ...  issue_price  csrc_approval_date      rice_create_tm
order_book_id initial_info_date                                  ...
000001.XSHE   2009-06-13             非公开发行     实施完成  2010-09-17  ...        18.26          2010-06-29 2023-02-01 10:54:35
              2010-09-02             非公开发行     实施完成  2011-08-05  ...        17.75          2011-06-29 2023-02-01 10:54:35
...
```
