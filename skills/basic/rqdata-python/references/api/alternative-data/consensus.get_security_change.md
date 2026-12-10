# consensus.get_security_change

<a id="rqdata-API-get_security_change"></a>
<a id="rqdata-API-get_security_change-params"></a>
<a id="rqdata-API-get_security_change-return"></a>
<a id="rqdata-API-get_security_change-example"></a>

模块：一致预期、新闻与 ESG。来源：`rqdatac/services/consensus.py` 中的 `get_security_change`（第 687 行）。

```python
consensus.get_security_change(order_book_ids, start_date=None, end_date=None, stat_periods=None)
```

获取机构报告统计周期内个股调整明细数据

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

起始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`stat_periods`** — `str | list[str], optional`

统计周期，不传入默认返回全部，支持传入
WEEK1，一周(上周)
MON1，一月
MON3，三月
MON6，六月
YEAR1，一年

## 返回

pandas.DataFrame
包含以下字段：

- stat_period : str, 统计周期，WEEK1，一周(上周); MON1，一月; MON3，三月; MON6，六月; YEAR1，一年

- institute : str, 研究机构

- adjust_classification : int, 调整类别
    1 盈利预测调高;
    2 盈利预测调低;
    3 投资评级调高;
    4 投资评级调低;
    5 盈利预测维持;
    6 投资评级维持;

## 示例

获取近 3 个月 000001.XSHG 机构报告统计周期内个股调整明细

```pycon
>>> rqdatac.consensus.get_security_change('000001.XSHE',start_date=None,end_date=None,stat_periods=None)
```

stat_period institute  adjust_classification
order_book_id date
000001.XSHE   2023-04-14        Mon1      长城证券                      5
              2023-04-14        Mon1      长城证券                      6
              2023-04-14        Mon3      长城证券                      2
              2023-04-14        Mon3      长城证券                      6
              2023-04-14        Mon6      长城证券                      2
...                              ...       ...                    ...
              2023-07-07       Year1    华泰金融控股                      6
              2023-07-07        Mon3      海通国际                      6
              2023-07-07        Mon6      海通国际                      6
              2023-07-07       Year1      海通国际                      1
              2023-07-07       Year1      海通国际                      6

```pycon
>>> rqdatac.consensus.get_security_change('000001.XSHE',start_date=20230602,end_date=20230602,stat_periods=['WEEK1'])
```

stat_period institute  adjust_classification
order_book_id date
000001.XSHE   2023-06-02       Week1      长城证券                      5
              2023-06-02       Week1      长城证券                      6
              2023-06-02       Week1      中金公司                      6
              2023-06-02       Week1      广发证券                      5
              2023-06-02       Week1      广发证券                      6
              2023-06-02       Week1      海通国际                      6
