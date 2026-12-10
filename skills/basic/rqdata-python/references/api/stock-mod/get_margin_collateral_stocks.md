# get_margin_collateral_stocks

<a id="rqdata-API-get_margin_collateral_stocks"></a>
<a id="rqdata-API-get_margin_collateral_stocks-params"></a>
<a id="rqdata-API-get_margin_collateral_stocks-return"></a>
<a id="rqdata-API-get_margin_collateral_stocks-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/stock_status.py` 中的 `get_margin_collateral_stocks`（第 1647 行）。

```python
get_margin_collateral_stocks(order_book_ids, start_date=None, end_date=None, fields=None, market='cn')
```

获取融资融券担保股票每日统计

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，给出单个或多个 order_book_id

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`fields`** — `str | list[str], optional`

可选字段见下方返回，若不指定，则默认获取所有字段

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 (order_book_id, date)。
索引项说明：order_book_id（str, 合约代码）；date（pandas.Timestamp, 日期）。
包含以下数据列：

- prev_collateral_quantity : float, 上一交易日担保证券数量（股）

- collateral_quantity_change : float, 当日担保证券数量变动（股）

- collateral_quantity : float, 当日担保证券数量（股）

- collateral_market_value : float, 担保证券市值（元）

- total_market_value : float, 该证券总市值（元）

- collateral_market_value_ratio : float, 担保证券市值占该证券总市值比重（小数）

## 示例

获取 300215.XSHE 20160901 ~ 20160910 的融资融券担保股票每日统计数据

```pycon
>>> rqdatac.get_margin_collateral_stocks('300215.XSHE', 20160901, 20160910)
                          prev_collateral_quantity  collateral_quantity_change  collateral_quantity  collateral_market_value  total_market_value  collateral_market_value_ratio
order_book_id date
300215.XSHE   2016-09-01                27023513.0                   1206660.0           28230173.0             5.039086e+08        1.353606e+10                       0.037227
              2016-09-02                28230173.0                   1329152.0           29559325.0             5.317723e+08        1.364222e+10                       0.038980
              2016-09-05                29559325.0                   -247002.0           29312323.0             5.537098e+08        1.432471e+10                       0.038654
              2016-09-06                29312323.0                   -107654.0           29204669.0             5.735797e+08        1.489345e+10                       0.038512
              2016-09-07                29204669.0                    221353.0           29426022.0             5.685107e+08        1.465079e+10                       0.038804
              2016-09-08                29426022.0                   -438446.0           28987576.0             5.719249e+08        1.496170e+10                       0.038226
              2016-09-09                28987576.0                  -1722722.0           27264854.0             5.452971e+08        1.516645e+10                       0.035954
```
