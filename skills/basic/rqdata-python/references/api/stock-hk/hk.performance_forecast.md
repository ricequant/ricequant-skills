# hk.performance_forecast

<a id="rqdata-API-hk_performance_forecast"></a>
<a id="rqdata-API-hk_performance_forecast-params"></a>
<a id="rqdata-API-hk_performance_forecast-return"></a>
<a id="rqdata-API-hk_performance_forecast-example"></a>

模块：港股。来源：`rqdatac_hk/api.py` 中的 `performance_forecast`（第 138 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [财务指标口径](../../financial-conventions.md)

Python 使用本接口需安装 `rqdatac_hk` 扩展包。CLI 无需安装此 Python 扩展。

港股查询须显式传入 `market='hk'`；下方签名保留源码默认值。

```python
hk.performance_forecast(order_book_ids, info_date=None, fields=None, market='hk')
```

查询港股业绩预告数据。

获取港股公司对即将到来的财务报告期的业绩预期信息。若不填 ``info_date``，
则返回全部业绩预告；若填写，则返回公告日期不晚于该日期的记录。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id 或 order_book_id list。

**`info_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

公告日期。若不填，则返回全部业绩预告；若填写，则返回公告日期不晚于该日期的记录。

**`fields`** — `str | list[str], optional`

查询的预告数值字段，默认 None，返回全部可选字段。
可选 forecast_amount_floor、forecast_amount_ceiling、forecast_growth_rate_floor、forecast_growth_rate_ceiling、prev_period_amount。

**`market`** — `str, optional`

市场代码，默认为 'hk'，仅支持香港市场。

## 返回

pandas.DataFrame | None
以 ``order_book_id``、``info_date`` 为 MultiIndex。
无数据时返回 None。period_start、period_end、forecast_type、forecast_description、currency、
period_months、if_newest、if_face_change 和 rice_create_tm 固定返回；预告数值字段由 fields 决定。

- period_start : pandas.Timestamp, 报告期起始日

- period_end : pandas.Timestamp, 报告期截止日

- forecast_type : str, 整体业绩预期

- forecast_description : str, 预计对象

- currency : str, 货币单位

- period_months : int, 报告期长度，即业绩期间的覆盖长度，例如截至某个 end_date 的 6、12、15 个月等

- if_newest : int, 是否为最新的业绩预测，1=最新，2=非最新

- if_face_change : int, 是否变脸（预测修正），1=变脸，2=未变脸

- forecast_amount_floor : float, 本期预测金额下限

- forecast_amount_ceiling : float, 本期预测金额上限

- forecast_growth_rate_floor : float, 本期增长幅度下限

- forecast_growth_rate_ceiling : float, 本期增长幅度上限

- prev_period_amount : float, 上期同比金额

## 示例

获取 00434.XHKG 截至 2025-06-01 的历史业绩预告，展示前两条记录：

```pycon
>>> rqdatac.hk.performance_forecast('00434.XHKG', info_date='2025-06-01')
                         period_start period_end forecast_type  ... forecast_growth_rate_ceiling prev_period_amount      rice_create_tm
order_book_id info_date                                         ...
00434.XHKG    2017-02-10   2016-01-01 2016-12-31            预增  ...                          0.3                NaN 2026-10-16 20:00:23
              2018-07-31   2018-01-01 2018-06-30            预减  ...                         -0.3                NaN 2026-10-16 20:00:23
...
```
