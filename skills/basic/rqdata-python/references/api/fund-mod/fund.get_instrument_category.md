# fund.get_instrument_category

<a id="rqdata-API-fund-get_instrument_category"></a>
<a id="rqdata-API-fund-get_instrument_category-params"></a>
<a id="rqdata-API-fund-get_instrument_category-return"></a>
<a id="rqdata-API-fund-get_instrument_category-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_instrument_category`（第 2019 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_instrument_category(order_book_ids, date=None, category_type=None, source='gildata', market='cn')
```

获取合约所属风格分类

## 参数

**`order_book_ids`** — `str | list[str]`

单个合约字符串或合约列表，如 '000001' 或 ['000001', '000003']

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

日期，默认为最新

**`category_type`** — `str | list[str], optional`

可传入list，不指定则返回全部。可选：value - 价值风格，size - 规模风格，operating_style - 操作风格，
duration - 久期分布，bond_type - 券种配置，industry_citics - 基金行业板块，concept - 基金概念板块，
investment_style - 基金投资风格，universe - 基金属性，structured_fund - 分级基金标签，fund_type - 基金分类

- fund_type : 基金分类（聚源）；备注：该分类数据返回结构与其他不同，需要单独调取

- industry_citics : 行业分类（中信一级）

- investment_style : 投资风格分类

- structured_fund : 分级基金标识

- universe : 基金属性；备注：返回值参照：`close_end` - 封闭型基金，`open_end` - 开放型基金，`fund_of_etf` - ETF 联接基金，`lof` - LOF，`etf` - ETF


**`source`** — `str, optional`

分类来源。gildata: 聚源

**`market`** — `str, optional`

指定市场，目前仅支持中国市场('cn')

## 返回

pandas.DataFrame
包含以下字段：

- category_type : str, 分类类型

- category_index : str, 基金细分分类指数代码

- category : str, 基金细分分类名称

- first_type_code : str, 一级分类代码 （仅限 category_type='fund_type' ）

- first_type : str, 一级分类名称 （仅限 category_type='fund_type' ）

- second_type_code : str, 二级分类代码 （仅限 category_type='fund_type' ）

- second_type : str, 二级分类名称 （仅限 category_type='fund_type' ）

- third_type_code : str, 三级分类代码 （仅限 category_type='fund_type' ）

- third_type : str, 三级分类名称 （仅限 category_type='fund_type' ）

## 示例

不指定 category_type，获取 000001 默认分类类型数据

```pycon
>>> fund.get_instrument_category('000001')
                            category  category_index
order_book_id category_type
000001        value               blend         1014002
              operating_style  flexible         1015003
...
```

指定获取基金的基金属性、概念板块

```pycon
>>> fund.get_instrument_category('000001', category_type=['universe', 'concept'])
                            category_index  category
order_book_id category_type
000001        concept              1010054    MSCI概念
              universe                 NaN  open_end
...
```
