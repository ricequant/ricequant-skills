# get_stock_connect_quota

<a id="rqdata-API-get_stock_connect_quota"></a>
<a id="rqdata-API-get_stock_connect_quota-params"></a>
<a id="rqdata-API-get_stock_connect_quota-return"></a>
<a id="rqdata-API-get_stock_connect_quota-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/stock_status.py` 中的 `get_stock_connect_quota`（第 100 行）。

```python
get_stock_connect_quota(connect=None, start_date=None, end_date=None, fields=None)
```

获取沪深港通历史每日额度数据

## 参数

**`connect`** — `str | list[str], optional`

默认返回全部 connect
1、输入'hk_to_sh'返回沪股通的额度信息。
2、输入'hk_to_sz'返回深股通的额度信息。
3、输入'sh_to_hk'返回港股通（上海）的额度信息。
4、输入'sz_to_hk'返回港股通（深圳）的额度信息

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

默认为全部历史数据

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

默认为最新日期

**`fields`** — `str | list[str], optional`

默认为所有字段。见下方列表

## 返回

pandas.DataFrame
包含以下字段：

- quota_balance : float, 余额

- quota_balance_ratio : float, 占比

- buy_turnover : float, 买方金额

- sell_turnover : float, 卖方金额

## 示例

```pycon
>>> rqdatac.get_stock_connect_quota(
...     connect=['hk_to_sh', 'hk_to_sz'],
...     start_date='2024-06-03',
...     end_date='2024-06-07',
... )
                     buy_turnover  sell_turnover  quota_balance  quota_balance_ratio
datetime   connect
2024-06-03 hk_to_sh  3.589303e+10   3.463084e+10   4.980348e+10                 0.95
           hk_to_sz  3.320211e+10   3.292492e+10   5.080559e+10                 0.97
...
```
