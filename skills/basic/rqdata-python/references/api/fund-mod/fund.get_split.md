# fund.get_split

<a id="rqdata-API-fund-get_split"></a>
<a id="rqdata-API-fund-get_split-params"></a>
<a id="rqdata-API-fund-get_split-return"></a>
<a id="rqdata-API-fund-get_split-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_split`（第 581 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_split(order_book_ids, market='cn')
```

获取基金拆分信息

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`market`** — `str, optional`

(Default value = "cn")

## 返回

pandas.DataFrame | None
索引为 (order_book_id, ex_dividend_date)；ex_dividend_date 为除权除息日。无数据时返回 None。
包含以下数据列：

- split_ratio : float, 拆分折算比例，1 拆几

## 示例

```pycon
>>> fund.get_split('000246')
                                split_ratio
order_book_id ex_dividend_date
000246        2013-11-01           1.004993
              2013-12-02           1.004531
...
```
