# get_block_trade

<a id="rqdata-API-get-block-trade"></a>
<a id="rqdata-API-get_block_trade-params"></a>
<a id="rqdata-API-get_block_trade-return"></a>
<a id="rqdata-API-get_block_trade-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/market_data.py` 中的 `get_block_trade`（第 709 行）。

```python
get_block_trade(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取大宗交易数据。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
包含以下字段：

- price : float, 成交价

- volume : float, 成交量

- total_turnover : float, 成交额

- buyer : str, 买方营业部

- seller : str, 卖方营业部

- rice_create_tm : pandas.Timestamp, 米筐入库时间

## 示例

获取单个合约大宗交易数据

```pycon
>>> rqdatac.get_block_trade('000001.XSHE','20190101','20191010')
                        price    volume  total_turnover                  buyer                  seller
order_book_id trade_date
000001.XSHE   2019-02-28  11.16    289300    3.228588e+06   广发证券股份有限公司汕头珠池路证券营业部    中信证券股份有限公司汕头海滨路证券营业部
              2019-05-06  12.47  36000000    4.489200e+08        华泰证券股份有限公司河南分公司         华泰证券股份有限公司河南分公司
```
