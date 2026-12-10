# fund.get_transition_info

<a id="rqdata-API-fund-get_transition_info"></a>
<a id="rqdata-API-fund-get_transition_info-params"></a>
<a id="rqdata-API-fund-get_transition_info-return"></a>
<a id="rqdata-API-fund-get_transition_info-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_transition_info`（第 2514 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_transition_info(order_book_ids, market='cn')
```

获取基金转型信息

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pandas.DataFrame
索引为 (order_book_id, transition_time)。
索引项说明：order_book_id（str, 基金合约号）；transition_time（str, 转型次数。'0'-原始基金，'1'-第一次转型后基金，'2'-第二次转型后基金，以此类推）。
包含以下数据列：

- abbrev_symbol : str, 基金简称

- symbol : str, 基金全称

- amc : str, 基金公司名称

- establishment_date : pandas.Timestamp, 成立日

- listed_date : pandas.Timestamp, 上市日

- de_listed_date : pandas.Timestamp, 退市日

- stop_date : pandas.Timestamp, 终止日

- accrued_daily : str, 货币基金收益分配方式(份额结转方式) 按日结转还是其他结转

## 示例

```pycon
>>> fund.get_transition_info('000014')
                          abbrev_symbol  accrued_daily         amc  ... listed_date   stop_date      symbol
order_book_id transition_time                                           ...
000014        0                       华夏一年债          False  华夏基金管理有限公司  ...  2013-03-19  2014-03-19  华夏一年定期开放债券
              1                        华夏聚利          False  华夏基金管理有限公司  ...  2014-03-19  0000-00-00       华夏聚利债券
```
