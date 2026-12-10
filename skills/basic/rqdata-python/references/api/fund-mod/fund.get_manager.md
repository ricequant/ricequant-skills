# fund.get_manager

<a id="rqdata-API-fund-get_manager"></a>
<a id="rqdata-API-fund-get_manager-params"></a>
<a id="rqdata-API-fund-get_manager-return"></a>
<a id="rqdata-API-fund-get_manager-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_manager`（第 657 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_manager(order_book_ids, market='cn')
```

获取指定基金的基金经理管理信息

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码，str 或 list of str

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pandas.DataFrame | None
以 (order_book_id, id) 为索引。
索引项说明：id（str, 基金经理代码）。
无数据时返回 None。
包含以下数据列：

- name : str, 基金经理名称

- days : int, 基金经理管理当前基金累计天数

- start_date : pandas.Timestamp, 基金经理开始管理当前基金的日期

- end_date : pandas.Timestamp, 基金经理结束管理当前基金的日期（NaT 代表任职至今）

- return : float, 基金经理任职回报

- title : str, 职位

## 示例

获取单只基金的基金经理管理信息

```pycon
>>> fund.get_manager('000001')
                        name  days start_date   end_date    return   title
order_book_id id
000001        101000229  王亚伟  1211 2001-12-18 2005-04-12  0.135538    基金经理
              101002472   乔巍   730 2002-07-01 2004-06-30  0.004157  基金经理助理
...
```

获取基金列表的基金经理管理信息

```pycon
>>> fund.get_manager(['160224', '217019'])
                        name  days start_date   end_date    return title
order_book_id id
160224        101002093  艾小军  2079 2015-03-26 2020-12-03  0.056376  基金经理
              101002093  艾小军  2191 2020-12-03        NaT -0.191471  基金经理
...
```
