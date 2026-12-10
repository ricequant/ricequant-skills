# get_special_treatment_info

<a id="rqdata-API-get-special-treatment-info"></a>
<a id="rqdata-API-get-special-treatment-info-params"></a>
<a id="rqdata-API-get-special-treatment-info-return"></a>
<a id="rqdata-API-get-special-treatment-info-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/stock_status.py` 中的 `get_special_treatment_info`（第 1016 行）。

```python
get_special_treatment_info(order_book_ids, market='cn')
```

获取合约特殊处理状态信息。

## 参数

**`order_book_ids`** — `str | list[str]`

给出单个或多个 order_book_id

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 (order_book_id, change_date)。
索引项说明：change_date（pandas.Timestamp, 特别处理(或撤销)实施日期）。
包含以下数据列：

- info_date : pandas.Timestamp, 信息发布日期

- symbol : str, 证券简称

- type : str, 特别处理(或撤销)类别

- description : str, 特别处理(或撤销)事项描述

- rice_create_tm : pandas.Timestamp, 米筐入库时间

## 示例

获取单个合约特殊处理状态数据

```pycon
>>> rqdatac.get_special_treatment_info('000020.XSHE')
                           info_date    symbol        type              description
order_book_id change_date
000020.XSHE   1999-04-27   1999-04-24   ST华发Ａ       ST
              2000-03-29   2000-03-28   深华发Ａ       撤销ST
              2004-04-27   2004-04-26   ST华发Ａ       ST                None
```
