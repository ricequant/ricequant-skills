# fund.all_instruments

<a id="rqdata-API-fund-all_instruments"></a>
<a id="rqdata-API-fund-all_instruments-params"></a>
<a id="rqdata-API-fund-all_instruments-return"></a>
<a id="rqdata-API-fund-all_instruments-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `all_instruments`（第 223 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.all_instruments(date=None, market='cn')
```

获取所有公募基金信息

## 参数

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

默认 None，不按上市日期筛选。指定日期时仅保留上市日期早于该日期的基金；不会根据退市日期过滤。

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pandas.DataFrame
包含以下字段：

- order_book_id : str, 合约代码

- symbol : str, 证券的简称

- amc : str, 基金公司

- fund_manager : str, 基金经理

- establishment_date : pandas.Timestamp, 基金成立日期

- listed_date : pandas.Timestamp, 基金上市日

- transition_time : str, 转型次数。'0'-原始基金，'1'-第一次转型后基金，'2'-第二次转型后基金，以此类推

- accrued_daily : str, 货币基金收益分配方式(份额结转方式) 按日结转还是其他结转

- de_listed_date : pandas.Timestamp, 基金退市日

- stop_date : pandas.Timestamp, 基金终止日

- exchange : str, 交易所，'XSHE' - 深交所, 'XSHG' - 上交所

- benchmark : str, 业绩比较基准

- latest_size : float, 最新基金规模（单位：元）

- fund_type : str, 基金类型

## 示例

```pycon
>>> fund.all_instruments()[['order_book_id', 'symbol', 'fund_type']]
  order_book_id              symbol fund_type
0        000001          华夏成长证券投资基金    Hybrid
1        000003  中海可转换债券债券型证券投资基金A类      Bond
...
```
