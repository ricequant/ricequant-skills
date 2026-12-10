# get_leader_shares_change

<a id="rqdata-API-get_leader_shares_change"></a>
<a id="rqdata-API-get_leader_shares_change-params"></a>
<a id="rqdata-API-get_leader_shares_change-return"></a>
<a id="rqdata-API-get_leader_shares_change-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/market_data.py` 中的 `get_leader_shares_change`（第 1244 行）。

```python
get_leader_shares_change(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取高管持股变动数据

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，根据变动日期查询

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，根据变动日期查询

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 (order_book_id, change_date)。
索引项说明：order_book_id（str, 合约代码）；change_date（pandas.Timestamp, 变动日期）。
包含以下数据列：

- leader_name : str, 姓名

- position : str, 职务

- shares_change : float, 变动数(股)

- current_shares : float, 变动后持股数(股)

- ratio_change : float, 变动比例(%)

- price_change : float, 变动价格

- change_reason : str, 变动原因

## 示例

获取单只股票指定时间内的持股变动

```pycon
>>> rqdatac.get_leader_shares_change('002559.XSHE',start_date= 20250723 ,end_date=20250729 , market='cn')
                         leader_name position shares_change current_shares ratio_change price_change change_reason rice_create_tm
order_book_id change_date
002559.XSHE 2025-07-25 潘恩海 董事、高管 -701700.0 4349800.0 0.12764 9.86 竞价交易 2025-08-11 14:22:46
            2025-07-25 朱鹏程 董事、高管 -200000.0 4771000.0 0.03638 9.85 竞价交易 2025-08-11 14:22:46
```
