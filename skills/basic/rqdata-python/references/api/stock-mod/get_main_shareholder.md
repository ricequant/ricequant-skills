# get_main_shareholder

<a id="rqdata-API-get_main_shareholder"></a>
<a id="rqdata-API-get_main_shareholder-params"></a>
<a id="rqdata-API-get_main_shareholder-return"></a>
<a id="rqdata-API-get_main_shareholder-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/basic.py` 中的 `get_main_shareholder`（第 2058 行）。

```python
get_main_shareholder(order_book_ids, start_date=None, end_date=None, is_total=False, start_rank=None, end_rank=None, market='cn')
```

获取 A 股主要股东构成及*持流通 A 股数量*比例、持股性质等信息，通常为前十位。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期，默认为去年当日。

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，默认为查询当日。

**`is_total`** — `bool, optional`

默认为 False, 即基于持有 A 股流通股。若为 True 则基于所有发行出的 A 股。

**`start_rank`** — `int, optional`

排名开始值

**`end_rank`** — `int, optional`

排名结束值 ,start_rank ,end_rank 不传参时返回全部的十位股东名单

**`market`** — `str, optional`

市场，默认'cn'为中国内地市场。

## 返回

pandas.DataFrame
索引为 (order_book_id, info_date), info_date 为公共发布日。
包含以下数据列：

- end_date : pandas.Timestamp, 截止日期

- rank : int, 排名

- shareholder_name : str, 股东名称

- shareholder_attr : str, 股东属性

- shareholder_kind : str, 股东性质

- shareholder_type : str, 股东类别

- hold_percent_total : float, 占股比例（%） 当 fields='total'时，持股数(股)/总股本*100。

- hold_percent_float : float, 占流通 A 股比例（%）,无限售流通 A 股/已上市流通 A 股（不含高管股）*100

- share_pledge : float, 股权质押涉及股数（股）

- share_freeze : float, 股权冻结涉及股数（股）

- rice_create_tm : pandas.Timestamp, 米筐入库时间

## 示例

获取平安银行在 2018 年三月上旬的主要的 A 股股东名单

```pycon
>>> get_main_shareholder('000001.XSHE', start_date='20180301', end_date='20180315', is_total=False)
            end_date  rank  shareholder_name                          shareholder_attr  shareholder_kind  shareholder_type  hold_percent_total  hold_percent_float
info_date
2018-03-15  2017-12-31  1      中国平安保险(集团)股份有限公司-集团本级-自有资金       企业           金融机构—保险公司       None             48.095791         48.813413
2018-03-15  2017-12-31  2      中国平安人寿保险股份有限公司-自有资金                 企业          金融机构—保险公司       None            6.112042            6.203238
```
