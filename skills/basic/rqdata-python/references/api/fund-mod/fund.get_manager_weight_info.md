# fund.get_manager_weight_info

<a id="rqdata-API-fund-get_manager_weight_info"></a>
<a id="rqdata-API-fund-get_manager_weight_info-params"></a>
<a id="rqdata-API-fund-get_manager_weight_info-return"></a>
<a id="rqdata-API-fund-get_manager_weight_info-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_manager_weight_info`（第 2693 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_manager_weight_info(managers, start_date=None, end_date=None, asset_type='stock', manage_type='all', market='cn')
```

获取基金经理人在管产品权重信息

## 参数

**`managers`** — `str | list[str]`

可传入基金经理 id 或名字。名字与 id 不能同时传入

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期, start_date ,end_date 不传参数时默认返回所有数据

**`asset_type`** — `str, optional`

在管基金类型，默认为 stock。stock - 股票型，bond - 债券型

**`manage_type`** — `str, optional`

管理方式，默认为 all。independent - 独立管理，all - 所有参与管理

**`market`** — `str, optional`

指定市场，目前仅有中国市场('cn')的基金经理人衍生数据

## 返回

pandas.DataFrame
索引为 (manager_id, datetime)。
索引项说明：datetime（pandas.Timestamp, 在管时间）。
包含以下数据列：

- order_book_id : str, 在管基金代码

- weight : float, 基金占经理人当期管理所有基金的规模比例

- manager_name : str, 经理人名字

## 示例

获取 id 为 101002315 的基金经理在管产品权重信息

```pycon
>>> fund.get_manager_weight_info('101002315',asset_type='bond',manage_type='independent',start_date=20200101)
manager_id datetime    order_book_id    weight manager_name
101002315  2020-03-31        007834      0.297317  蔡宾
101002315  2020-03-31        007833      0.297317  蔡宾
...
```

获取某基金经理在管产品权重信息

```pycon
>>> fund.get_manager_weight_info('李博',asset_type='stock',manage_type='independent',start_date=20200101)
manager_id datetime    order_book_id    weight manager_name
101001503  2020-03-31        001144      0.389673  李博
101001503  2020-03-31        090004      0.610327  李博
...
```
