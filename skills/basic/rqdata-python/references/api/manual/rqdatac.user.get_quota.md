# rqdatac.user.get_quota

<a id="rqdata-API-user-get_quota"></a>

模块：账户信息与配额。来源：`rqdatac/services/basic.py` 中的 `get_quota`（第 2713 行）。

```python
user.get_quota()
```

获取用户配额信息

返回：dict
    bytes_limit：每日流量使用上限（单位为字节），如为0则表示不受限
    bytes_used：当日已用流量（单位为字节）
    remaining_days：账号剩余有效天数, 如为0则表示不受限
    license_type：账户类型(FULL: 付费类型，TRIAL: 试用类型， EDU: 教育网类型, OTHER: 其他类型)

## 示例

返回示例，数值随账号和使用情况变化。

```pycon
>>> rqdatac.user.get_quota()
{'bytes_limit': 0, 'bytes_used': 954,
 'remaining_days': 16, 'license_type': 'TRIAL'}
```
