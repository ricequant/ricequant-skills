# get_investor_qa

<a id="rqdata-API-get_investor_qa"></a>
<a id="rqdata-API-get_investor_qa-params"></a>
<a id="rqdata-API-get_investor_qa-return"></a>
<a id="rqdata-API-get_investor_qa-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/stock_status.py` 中的 `get_investor_qa`（第 1184 行）。

```python
get_investor_qa(order_book_ids, start_date=None, end_date=None, market='cn')
```

获取合约投资者问答数据

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，给出单个或多个 order_book_id

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期。注：如使用开始日期，则必填结束日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期。注：若使用结束日期，则开始日期必填

**`market`** — `str, optional`

默认是中国内地市场('cn')

## 返回

pandas.DataFrame
索引为 (order_book_id, date)。
索引项说明：order_book_id（str, 合约代码）；date（pandas.Timestamp, 提问发布时间）。
包含以下数据列：

- info_source : str, 提问来源

- questioner : str, 提问者

- question_text : str, 提问内容

- reply_text : str, 回复内容

- reply_time : pandas.Timestamp, 回复时间

- rice_create_tm : pandas.Timestamp, 米筐入库时间

## 示例

获取单个合约投资者问答数据

```pycon
>>> rqdatac.get_investor_qa('300057.XSHE')
                            info_source     questioner                                      question_text                                         reply_text reply_time      rice_create_tm
order_book_id date
300057.XSHE   2026-05-07         深交所互动易  cninfo1240980     尊敬的董秘你好，请问贵公司在铜箔产业方面有哪些产品和技术能支持未来铜箔领域的创新发展呢？谢谢  您好，公司已开发了复合铜箔产品，其产业化进程尚在推进中；公司已取得发明专利“一种专用于超低轮... 2026-05-21 2026-05-22 11:18:49
              2026-05-10         深交所互动易     irm1891252  尊敬的董秘您好，留意到公司在功能膜领域积累了磁控溅射镀膜、电子束镀膜、纳米涂布等技术，请问这...                  您好，团队会持续关注行业技术发展，积极拓展应用市场。感谢您的关注。 2026-05-21 2026-05-22 11:18:49
              2026-05-10         深交所互动易     irm1891252                尊敬的董秘您好，请问万顺车衣目前有供货小米新能源汽车和华为新能源汽车吗  您好，公司车衣膜主打自主品牌RIEOS锐昂，销售目前主要以经销商、4S渠道等为主，产品广泛应... 2026-05-21 2026-05-22 11:18:49
              2026-05-10         深交所互动易     irm1891252  尊敬的董秘您好，请问作为世优科技第三大股东（持股3.26%），目前有切入人形机器人概念的动作...        您好，公司投资参股的世优科技公司是全栈式虚拟技术及体验的解决方案提供商。感谢您的关注。 2026-05-21 2026-05-22 11:18:49
              2026-05-12         深交所互动易     irm1891252        尊敬的董秘您好，请问公司目前有哪些产品参与5.13的电池展会呢，目前公司的产销情况如何    您好，安徽中基电池铝箔产品已在该展会上展出，产销情况敬请关注公司披露的定期报告。感谢您的关注。 2026-05-21 2026-05-22 11:18:49
              2026-05-12         深交所互动易     irm1891252                        尊敬的董秘您好，请问公司目前跟宁德时代的合作主要有哪些                  您好，公司电池铝箔产品稳定供应下游多家头部电池企业。感谢您的关注。 2026-05-21 2026-05-22 11:18:49
              2026-05-15         深交所互动易   cninfo611907                              公司光电薄膜是否可以应用于光通信模块领域？     您好，公司目前不涉及该业务领域，团队会持续关注行业技术发展，积极拓展应用市场。感谢您的关注。 2026-05-21 2026-05-22 11:18:49
```
