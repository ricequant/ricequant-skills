# current_stock_connect_quota

<a id="rqdata-API-current_stock_connect_quota"></a>
<a id="rqdata-API-current_stock_connect_quota-params"></a>
<a id="rqdata-API-current_stock_connect_quota-return"></a>
<a id="rqdata-API-current_stock_connect_quota-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/stock_status.py` 中的 `current_stock_connect_quota`（第 40 行）。

```python
current_stock_connect_quota(connect=None, fields=None)
```

获取沪深港通每日额度数据

## 参数

**`connect`** — `str | list[str], optional`

默认返回全部 connect
1、输入输入'hk_to_sh'返回沪股通的额度信息。
2、输入'hk_to_sz'返回深股通的额度信息。
3、输入'sh_to_hk'返回港股通（上海）的额度信息。
4、输入'sz_to_hk'返回港股通（深圳）的额度信息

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
>>> current_stock_connect_quota()
  buy_turnover sell_turnover quota_balance quota_balance_ratio
datetime connect
2020-05-26 16:10:00 sh_to_hk 5.463000e+09 3.548000e+09 3.969274e+10 0.945065
2020-05-26 15:01:00 hk_to_sh 1.115100e+10 1.015700e+10 5.024400e+10 0.960000
```
