# convertible.get_allotment_info

<a id="rqdata-API-convertible-get_allotment_info"></a>
<a id="rqdata-API-convertible-get_allotment_info-params"></a>
<a id="rqdata-API-convertible-get_allotment_info-return"></a>
<a id="rqdata-API-convertible-get_allotment_info-example"></a>

模块：可转债。来源：`rqdatac/services/convertible.py` 中的 `get_allotment_info`（第 1417 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
convertible.get_allotment_info(start_date=None, end_date=None, market='cn')
```

获取配债代码数据

## 参数

**`start_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

查询起始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pd.Timestamp, optional`

查询截止日期 start_date,end_date都不传参则返回全部; 传参则需要两个都传

**`market`** — `str, optional`

默认是中国内地市场('cn') 。可选'cn' - 中国内地市场；

## 返回

pd.DataFrame
stock_code为index 包含以下字段的DataFrame：

- allotment_code : str - 配售代码

- allotment_symbol : str - 配售名称

- listed_date : pd.Timestamp - 发行期起始日

- de_listed_date : pd.Timestamp - 发行期截止日

## 示例

获取 20000201 ~ 20000401 区间的配债代码数据

```pycon
>>> convertible.get_allotment_info(start_date=20000201, end_date=20000401)
            allotment_code allotment_symbol listed_date de_listed_date
stock_code
000898.XSHE      8898.XSHE             鞍钢配债  2000-03-15     2000-03-22
600009.XSHG    700009.XSHG             机场配债  2000-02-25     2000-03-08
```
