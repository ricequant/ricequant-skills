# fund.get_category_mapping

<a id="rqdata-API-fund-get_category_mapping"></a>
<a id="rqdata-API-fund-get_category_mapping-params"></a>
<a id="rqdata-API-fund-get_category_mapping-return"></a>
<a id="rqdata-API-fund-get_category_mapping-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_category_mapping`（第 2182 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_category_mapping(source='gildata', category_type=None, market='cn')
```

获取风格分类列表概览

## 参数

**`source`** — `str, optional`

分类来源。gildata: 聚源

**`category_type`** — `str | list[str], optional`

风格类型, 默认返回除 fund_type 以外的风格

**`market`** — `str, optional`

默认是中国内地市场('cn') 。

## 返回

pandas.DataFrame
索引为 category_type。
索引项说明：category_type（str, 分类类型）。
包含以下数据列：

- category : str, 分类名称 或 first_type/second_type/... 当 category_type='fund_type' 时

- category_index : str, 基金细分分类指数代码

- first_type_code : str, 一级分类代码 （仅限 category_type='fund_type' ）

- first_type : str, 一级分类名称 （仅限 category_type='fund_type' ）

- second_type_code : str, 二级分类代码 （仅限 category_type='fund_type' ）

- second_type : str, 二级分类名称 （仅限 category_type='fund_type' ）

- third_type_code : str, 三级分类代码 （仅限 category_type='fund_type' ）

- third_type : str, 三级分类名称 （仅限 category_type='fund_type' ）

- 价值风格 : category_type 英文：value；category 中文：成长；category 英文：growth；股债偏重：偏股型基金；category_type 英文：value；category 中文：价值；category 英文：value；股债偏重：偏股型基金；category_type 英文：value；category 中文：平衡；category 英文：blend；股债偏重：偏股型基金

- 规模风格 : category_type 英文：size；category 中文：大盘；category 英文：large；股债偏重：偏股型基金；category_type 英文：size；category 中文：小盘；category 英文：small；股债偏重：偏股型基金；category_type 英文：size；category 中文：中盘；category 英文：mid_cap；股债偏重：偏股型基金

- 操作风格 : category_type 英文：operating_style；category 中文：激进操作；category 英文：aggressive；股债偏重：偏股型基金；category_type 英文：operating_style；category 中文：灵活操作；category 英文：flexible；股债偏重：偏股型基金；category_type 英文：operating_style；category 中文：平均操作；category 英文：balanced；股债偏重：偏股型基金；category_type 英文：operating_style；category 中文：稳健操作；category 英文：moderate；股债偏重：偏股型基金；category_type 英文：operating_style；category 中文：积极操作；category 英文：active；股债偏重：偏股型基金

- 久期分布 : category_type 英文：duration；category 中文：1 年(含)以下；category 英文：1_year；股债偏重：偏债型基金；category_type 英文：duration；category 中文：1-3 年(含)；category 英文：1_to_3_years；股债偏重：偏债型基金；category_type 英文：duration；category 中文：3-5 年(含)；category 英文：3_to_5_years；股债偏重：偏债型基金；category_type 英文：duration；category 中文：5 年以上；category 英文：5_years；股债偏重：偏债型基金

- 券种配置 : category_type 英文：bond_type；category 中文：可转债；category 英文：convertible_bond；股债偏重：偏债型基金；category_type 英文：bond_type；category 中文：利率债；category 英文：interest_rate_bond；股债偏重：偏债型基金；category_type 英文：bond_type；category 中文：信用债；category 英文：credit_bond；股债偏重：偏债型基金

## 示例

```pycon
>>> fund.get_category_mapping()
category category_index
category_type
structured_fund   structured_fund           None
universe              fund_of_etf           None
...
```
