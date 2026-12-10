# convertible.rating


模块：可转债。来源：`rqdatac/services/convertible.py` 中的 `rating`（第 695 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
convertible.rating(date=None, credit_level=None, institution=None, rating_type=None, target='debt')
```

按评级条件筛选可转债或发行主体。

筛选存在符合条件评级记录的债券或主体，返回代码或主体名称列表，不返回评级明细。
此筛选针对符合日期条件的历史评级记录，不表示该债券或主体的最新评级一定满足筛选条件。

## 参数

**`date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询截止日期，默认 None，不限制评级日期。指定时仅匹配 credit_date 不晚于该日期的记录；
target='debt' 时还要求该日期位于债券起息日 value_date 与到期日 maturity_date 之间，包含两端。

**`credit_level`** — `str, optional`

信用等级，例如 'AAA'、'AA'；默认 None，不按信用等级筛选。

**`institution`** — `str, optional`

评级机构全称，例如 '中诚信国际信用评级有限责任公司'；默认 None，不按机构筛选。

**`rating_type`** — `str, optional`

评级类型，例如 '长期'、'短期'；默认 None，不按评级类型筛选。

**`target`** — `str, optional`

默认 'debt'，筛选债券评级；'issuer' 筛选发行主体评级。

## 返回

list[str]
target='debt' 时为去重的可转债 order_book_id 列表；target='issuer' 时为去重的发行主体名称列表。
无匹配结果时返回空列表。

## 示例

查询截至 2024-06-28 有 AAA 债券评级记录且在存续期内的转债，展示前三个代码：

```pycon
>>> rqdatac.convertible.rating(date='2024-06-28', credit_level='AAA', target='debt')
['110049.XSHG', '110053.XSHG', '110057.XSHG']
...
```

按发行主体评级筛选，展示前三个主体名称：

```pycon
>>> rqdatac.convertible.rating(date='2024-06-28', credit_level='AAA', target='issuer')
['万科企业股份有限公司', '三一重工股份有限公司', '上海国有资产经营有限公司']
...
```
