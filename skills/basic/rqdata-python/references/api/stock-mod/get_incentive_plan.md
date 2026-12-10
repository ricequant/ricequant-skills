# get_incentive_plan

<a id="rqdata-API-get-incentive-plan"></a>
<a id="rqdata-API-get-incentive-plan-params"></a>
<a id="rqdata-API-get-incentive-plan-return"></a>
<a id="rqdata-API-get-incentive-plan-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/stock_status.py` 中的 `get_incentive_plan`（第 1061 行）。

```python
get_incentive_plan(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取合约股权激励数据

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，给出单个或多个 order_book_id

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期。注：如使用开始日期，则必填结束日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期。注：若使用结束日期，则开始日期必填

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 (order_book_id, info_date)。
索引项说明：info_date（pandas.Timestamp, 信息发布日期）。
包含以下数据列：

- first_info_date : pandas.Timestamp, 首次信息发布日期

- effective_date : pandas.Timestamp, 生效日期

- shares_num : float, 激励股票数量

- incentive_price : float, 激励股票数量(股)

- incentive_mode : str, 激励模式

- info_type : str, 公告类型，草案或者调整

## 示例

获取单个合约股权激励数据

```pycon
>>> rqdatac.get_incentive_plan('002074.XSHE')
                              first_info_date   effective_date  shares_num    incentive_price incentive_mode info_type
order_book_id info_date
002074.XSHE   2021-08-28      2021-08-28        2021-08-28      29980000.0    39.30           股票期权        草案
              2022-04-29      2022-04-29        2022-04-29      60000000.0    18.77           股票期权        草案
```
