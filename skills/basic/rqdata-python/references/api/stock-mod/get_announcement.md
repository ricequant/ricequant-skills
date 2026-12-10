# get_announcement

<a id="rqdata-API-get-announcement"></a>
<a id="rqdata-API-get-announcement-params"></a>
<a id="rqdata-API-get-announcement-return"></a>
<a id="rqdata-API-get-announcement-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/stock_status.py` 中的 `get_announcement`（第 1244 行）。

```python
get_announcement(order_book_ids, start_date=None, end_date=None, fields=None, market='cn')
```

获取合约公司公告数据

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，给出单个或多个 order_book_id

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期。注：如使用开始日期，则必填结束日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期。注：若使用结束日期，则开始日期必填

**`fields`** — `str | list[str], optional`

可选字段见下方返回，若不指定，则默认获取所有字段

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 (order_book_id, info_date)。
索引项说明：order_book_id（str, 合约代码）；info_date（pandas.Timestamp, 发布日期）。
包含以下数据列：

- meida : str, 媒体出处

- category : str, 内容类别

- title : str, 标题

- language : str, 语言

- file_type : str, 文件格式

- info_type : str, 信息类别

- announcement_link : str, 公告链接

- create_tm : pandas.Timestamp, 入库时间

## 示例

获取一个合约某个时间段内的公司公告数据

```pycon
>>> rqdatac.get_announcement('000001.XSHE',20221001,20221010)
                          media  category                           title language file_type info_type                                  announcement_link           create_tm
order_book_id info_date
000001.XSHE   2022-10-09  中国货币网        16    平安银行股份有限公司2022年第117期同业存单发行公告     简体中文       PDF     发行上市书  https://www.chinamoney.com.cn/dqs/cm-s-notice-... 2022-10-09 16:43:03
              2022-10-10  中国货币网        99  平安银行股份有限公司2022年第117期同业存单发行情况公告     简体中文       PDF      临时公告  https://www.chinamoney.com.cn/dqs/cm-s-notice-... 2022-10-10 16:41:28
```
