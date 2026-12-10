# hk.get_announcement

<a id="rqdata-API-hk_get-announcement"></a>
<a id="rqdata-API-hk_get-announcement-params"></a>
<a id="rqdata-API-hk_get-announcement-return"></a>
<a id="rqdata-API-hk_get-announcement-example"></a>

模块：港股。来源：`rqdatac_hk/api.py` 中的 `get_announcement`（第 330 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_hk` 扩展包。CLI 无需安装此 Python 扩展。

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
hk.get_announcement(order_book_ids, start_date=None, end_date=None, fields=None, market='hk')
```

获取港股公司公告数据，包括标题及正文链接

## 参数

**`order_book_ids`** — `str | list[str]`

单个或多个股票合约代码，例如 '00001.XHKG'。

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，默认 None。起止日期均不指定时查询最近三个月；仅指定结束日期时，开始日期取结束日期前三个月。

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，默认 None。起止日期均不指定时截止到当天；仅指定开始日期时，结束日期取开始日期后三个月。

**`fields`** — `str | list[str], optional`

返回字段，默认 None，返回全部字段。
可选 media、first_category、second_category、third_category、title、language、file_type、announcement_link。

**`market`** — `str, optional`

市场代码，默认为 'hk'，仅支持香港市场。

## 返回

pandas.DataFrame | None
索引项说明：info_date（pandas.Timestamp, 发布日期）。
无数据时返回 None；否则以 (order_book_id, info_date) 为多层索引，默认包含以下数据列：

- media: 媒体名称

- first_category: 一级分类

- second_category: 二级分类

- third_category: 三级分类

- title: 公告标题

- language: 语言

- file_type: 文件类型

- announcement_link: 公告链接

- rice_create_tm: 米筐入库时间

## 示例

查询港股公告，仅展示前两条记录的标题和语言：

```pycon
>>> rqdatac.hk.get_announcement(
...     '00001.XHKG',
...     start_date='2025-01-02',
...     end_date='2025-01-10',
... )[['title', 'language']]
                                                                      title language
order_book_id info_date
00001.XHKG    2025-01-02  CKH HOLDINGS(00001)Monthly Returns - MONTHLY R...       英文
              2025-01-02  长和(00001)月报表截至2024年12月31日止月份之股份发行人的证券变动月报表(109...     繁体中文
...
```
