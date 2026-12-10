# convertible.get_latest_rating


模块：可转债。来源：`rqdatac/services/convertible.py` 中的 `get_latest_rating`（第 755 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
convertible.get_latest_rating(order_book_ids, date, institution=None, rating_type=None, target='debt')
```

获取指定日期及之前，各债券在各评级机构的最新评级记录。

按 order_book_id 和 institution 分组，在每组内选取 credit_date 最新的一条记录。
未限定 institution 时会返回各机构分别选取的最新记录，同一债券可对应多行。

## 参数

**`order_book_ids`** — `str | list[str]`

单个或多个可转债合约代码，例如 '110044.XSHG'。

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp`

必填，查询截止日期，返回 credit_date 不晚于该日期的评级记录。

**`institution`** — `str | list[str], optional`

评级机构全称或列表；默认 None，查询所有机构各自的最新记录。

**`rating_type`** — `str, optional`

评级类型，例如 '长期'；默认 None，不按类型筛选。
指定类型时，在该类型的记录中按债券和机构分别选取最新记录。

**`target`** — `str, optional`

默认 'debt'，查询债券评级；'issuer' 查询对应发行主体的评级。

## 返回

pandas.DataFrame | None
以 order_book_id 为索引，同一索引值可能出现多次；无数据时返回 None。
数据列：

- credit_date : pandas.Timestamp, 评级日期

- rating_type : str, 评级类型

- adjusted_direction : str, 评级调整方向，例如维持、上调、下调

- credit_level : str, 信用等级

- outlook : str, 评级展望，例如稳定

- institution : str, 评级机构全称

## 示例

查询截至 2024-06-28 的最新评级记录，展示前两条记录：

```pycon
>>> rqdatac.convertible.get_latest_rating('110044.XSHG', date='2024-06-28')
              credit_date rating_type adjusted_direction credit_level outlook   institution
order_book_id
110044.XSHG    2021-06-21          长期                 维持           AA      稳定  联合资信评估股份有限公司
110044.XSHG    2020-06-24          长期                 维持           AA      稳定    联合信用评级有限公司
...
```
