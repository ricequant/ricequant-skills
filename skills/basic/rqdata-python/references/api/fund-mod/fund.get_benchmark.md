# fund.get_benchmark

<a id="rqdata-API-fund-get_benchmark"></a>
<a id="rqdata-API-fund-get_benchmark-params"></a>
<a id="rqdata-API-fund-get_benchmark-return"></a>
<a id="rqdata-API-fund-get_benchmark-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_benchmark`（第 1978 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_benchmark(order_book_ids, market='cn')
```

获取基金基准

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pandas.DataFrame
包含以下字段：

- start_date : pandas.Timestamp, 起始日

- end_date : pandas.Timestamp, 截止日

- index_code : str, 指数代码

- index_name : str, 指数名称

- index_weight : float, 指数权重

## 示例

```pycon
>>> fund.get_benchmark('000006')
end_date index_code index_name index_weight
order_book_id start_date
000006 2019-02-15 2019-12-25 000905.XSHG 中证小盘500指数 0.75
2019-02-15 2019-12-25 B00009 活期存款利率(税后) 0.25
...
```
