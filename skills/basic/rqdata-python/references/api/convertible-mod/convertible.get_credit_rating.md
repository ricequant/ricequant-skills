# convertible.get_credit_rating

<a id="rqdata-API-convertible-get_credit_rating"></a>
<a id="rqdata-API-convertible-get_credit_rating-params"></a>
<a id="rqdata-API-convertible-get_credit_rating-params-desc"></a>
<a id="rqdata-API-convertible-get_credit_rating-return"></a>
<a id="rqdata-API-convertible-get_credit_rating-example"></a>

模块：可转债。来源：`rqdatac/services/convertible.py` 中的 `get_credit_rating`（第 1224 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
convertible.get_credit_rating(order_book_ids, start_date=None, end_date=None, institutions=None, market='cn')
```

查询可转债债项评级数据

## 参数

**`order_book_ids`** — `str | list[str]`

可转债合约代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

查询起始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

查询截止日期，start_date ,end_date 不传参数时默认返回所有数据

**`institutions`** — `str, optional`

默认返回所有评级机构。可选项见下方说明

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pd.DataFrame
包含以下字段的DataFrame：

- order_book_ids : str - 可转债合约代码

- credit_date : pd.Timestamp - 债项评级日期

- info_date : pd.Timestamp - 公告发布日期

- info_source : str - 信息来源

- institution : str - 债项评级机构

- credit : str - 债项评级

- rice_create_tm : pd.Timestamp - 米筐入库时间

## 说明

institutions 可选项：
上海新世纪资信评估投资服务有限公司, 上海资信有限公司, 东方金诚国际信用评估有限公司,
中债资信评估有限责任公司, 中国诚信信用管理股份有限公司, 中证鹏元资信评估股份有限公司,
中诚信国际信用评级有限责任公司, 中诚信证评数据科技有限公司, 云南省资信评估事务所,
大公国际资信评估有限公司, 大普信用评级股份有限公司, 安融信用评级有限公司,
惠誉博华信用评级有限公司, 惠誉国际信用评级有限公司, 标准普尔评级公司,
标普信用评级(中国)有限公司, 福建省资信评级委员会, 穆迪评级公司,
联合信用评级有限公司, 联合资信评估股份有限公司, 远东资信评估有限公司

## 示例

获取指定可转债 id 债项评级数据

```pycon
>>> convertible.get_credit_rating('110031.XSHG')
                        info_date info_source                                             institution          credit    rice_create_tm
order_book_id credit_date
110031.XSHG     2014-08-21 2015-06-10 6-10 资信评级机构为本次发行可转换公司债券出具的资信评级报告 联合信用评级有限公司    AAA   2023-12-11 07:00:18
                2015-07-31 2015-08-04 航天信息2014年可转换公司债券跟踪评级分析报告             联合信用评级有限公司     AAA   2023-12-11 07:00:18
...
```
