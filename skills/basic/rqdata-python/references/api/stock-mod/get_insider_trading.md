# get_insider_trading

<a id="rqdata-API-get_insider_trading"></a>
<a id="rqdata-API-get_insider_trading-params"></a>
<a id="rqdata-API-get_insider_trading-return"></a>
<a id="rqdata-API-get_insider_trading-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/market_data.py` 中的 `get_insider_trading`（第 1306 行）。

```python
get_insider_trading(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取股东增减持计划数据

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，根据公告日期查询

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，根据公告日期查询

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 (order_book_id, first_info_date)。
索引项说明：order_book_id（str, 合约代码）；first_info_date（pandas.Timestamp, 首次发布公告日）。
包含以下字段:

- info_date : pandas.Timestamp, 公告日期

- sharehold_name: str, 股东名称

- info_source: str, 信息来源

- change_direction: str, 变动方向

- change_begin_date: pandas.Timestamp, 变动开始日期

- change_end_date: pandas.Timestamp, 变动截止日期

- trade_type: str, 交易方式

- event_procedure: str, 事件进程

- price_ceiling: Optional[float], 价格上限

- price_floor: Optional[float], 价格下限

- share_ceiling: Optional[float], 变动股份数量上限（股/份)

- share_floor: Optional[float], 变动股份数量下限（股/份)

- ratio_ceiling: Optional[float], 变动比例上限（占总股本）

- ratio_floor: Optional[float], 变动比例下限（占总股份）

- capital_ceiling: Optional[float], 增持投入资金上限

- capital_floor: Optional[float], 增持投入资金下限

- rice_create_tm : pandas.Timestamp, 米筐入库时间

## 示例

获取单只股票指定时间内的增减持计划

```pycon
>>> rqdatac.get_insider_trading('000521.XSHE')
                                info_date shareholder_name  ...  ratio_ceiling ratio_floor
order_book_id first_info_date
000521.XSHE 2012-01-17   2012-01-17 四川长虹电器股份有限公司、长虹(香港)贸易有限公司  ...  0.05 None
            2023-05-25   2023-05-25                                    黄大年  ...  0.000087 None
```
