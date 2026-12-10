# fund.get_manager_info

<a id="rqdata-API-fund-get_manager_info"></a>
<a id="rqdata-API-fund-get_manager_info-params"></a>
<a id="rqdata-API-fund-get_manager_info-return"></a>
<a id="rqdata-API-fund-get_manager_info-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_manager_info`（第 745 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_manager_info(manager_id, fields=None, market='cn')
```

获取基金经理背景信息

## 参数

**`manager_id`** — `str | list[str]`

可传入基金经理 id 或名字。名字与 id 不能同时传入

**`fields`** — `str | list[str], optional`

对应返回字段，默认为所有字段

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pandas.DataFrame
索引为 id。
索引项说明：id（str, 基金经理代码）。
包含以下数据列：

- name : str, 基金经理名称

- gender : str, 性别

- region : str, 出生地

- birthdate : pandas.Timestamp, 生日

- education : str, 学历

- practice_date : pandas.Timestamp, 执业开始时间

- experience_time : float, 执业年限

- background : str, 个人简介

## 示例

获取单个基金经理背景信息

```pycon
>>> fund.get_manager_info('101002094',fields=None)
id chinesename gender region birthdate education practice_date  experience_time                                         background
101002094          胡剑      男     中国      None        硕士    2006-01-01             12.8      胡剑先生，经济学硕士。曾任易方达基金管理有限公...
```

获取多个基金经理背景信息

```pycon
>>> fund.get_manager_info(['101002094','101010264'],fields=None)
id chinesename gender region birthdate education practice_date  experience_time                                         background
101002094          胡剑      男     中国      None        硕士    2006-01-01             12.8      胡剑先生，经济学硕士。曾任易方达基金管理有限公...
101010264          刘杰   None   None      None        硕士    2010-01-01              8.8                                               核心人员
```
