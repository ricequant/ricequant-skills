# fund.get_holder_structure

<a id="rqdata-API-fund-get_holder_structure"></a>
<a id="rqdata-API-fund-get_holder_structure-params"></a>
<a id="rqdata-API-fund-get_holder_structure-return"></a>
<a id="rqdata-API-fund-get_holder_structure-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_holder_structure`（第 1878 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_holder_structure(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取基金持有人结构

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期, start_date ,end_date 不传参数时默认返回所有数据

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pandas.DataFrame
包含以下字段：

- date : pandas.Timestamp, 报告期

- info_date : pandas.Timestamp, 公告日期

- instl : float, 机构投资者持有份额(份)

- instl_weight : float, 构投资者持有份额占比(%)

- retail : float, 个人投资者持有份额(份)

- retail_weight : float, 个人投资者持有份额占比(%)

## 示例

```pycon
>>> fund.get_holder_structure('000001','20190101','20200101')
            instl instl_weight retail retail_weight
order_book_id date
000001 2019-06-30 16995587.39 0.40 4.277759e+09 99.60
2019-12-31 18827745.40 0.45 4.142996e+09 99.55
...
```
