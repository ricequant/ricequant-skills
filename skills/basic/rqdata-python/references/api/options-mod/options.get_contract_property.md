# options.get_contract_property

<a id="rqdata-API-options-get-contract_property"></a>
<a id="rqdata-API-options-get-contract_property-params"></a>
<a id="rqdata-API-options-get-contract_property-return"></a>
<a id="rqdata-API-options-get-contract_property-example"></a>

模块：期权。来源：`rqdatac/services/options.py` 中的 `get_contract_property`（第 327 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [期权口径](../../options-conventions.md)

```python
options.get_contract_property(order_book_ids, start_date=None, end_date=None, fields=None, market='cn')
```

获取 ETF 期权合约属性（时间序列）

获取期权每日合约属性数据，仅支持交易所 ETF 期权。和商品期权不同，ETF 期权执行价、
合约乘数等数据存在因标的分进行调整的情况，详情请参考 ETF 期权合约条款，通过该 API 可以追踪到它们的变动

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，start_date ,end_date 不传参数时默认返回所有数据

**`fields`** — `str | list[str], optional`

查询字段，可选字段见下方返回，默认返回所有字段

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pandas.DataFrame
索引为 (order_book_id, trading_date)。
返回包含以下字段的 DataFrame：

- product_name : str, 期权字母简称

- symbol : str, 合约简称

- contract_multiplier : float, 合约乘数

- strike_price : float, 期权行权价

## 示例

查询 ETF 期权 10002752 20210115 到 20210118 之间的合约属性数据

```pycon
>>> options.get_contract_property(order_book_ids='10002752', start_date='20210115',end_date='20210118')
                  contract_multiplier product_name strike_price symbol
order_book_id trading_date
10002752 2021-01-15 10000.0 510300P2103M04400 4.400 300ETF沽3月4400
          2021-01-18 10132.0 510300P2103A04400 4.343 XD300ETF沽3月4343A
```

查询 ETF 期权 90000493 和 10002752 在 20210115 -20210118 之间的执行价格数据

```pycon
>>> options.get_contract_property(order_book_ids=['90000493','10002752'], start_date='20210115',end_date='20210118',fields=['strike_price'])
                        strike_price
order_book_id trading_date
10002752     2021-01-15 4.400
              2021-01-18 4.343
90000493     2021-01-15 4.300
              2021-01-18 4.300
```
