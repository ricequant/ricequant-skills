# econ.get_cny_reference_rate

<a id="rqdata-API-econ-get_cny_reference_rate"></a>
<a id="rqdata-API-econ-get_cny_reference_rate-parameters"></a>
<a id="rqdata-API-econ-get_cny_reference_rate-return"></a>
<a id="rqdata-API-econ-get_cny_reference_rate-example"></a>

模块：宏观经济。来源：`rqdatac/services/econ.py` 中的 `get_cny_reference_rate`（第 455 行）。

```python
econ.get_cny_reference_rate(start_date=None, end_date=None, fields=None, tenor='spot')
```

获取货币对汇率数据

## 参数

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期

**`fields`** — `str | list[str], optional`

货币对名称，默认返回全部。可选字段：

- 100JPY/CNY : 100日元/人民币

- AUD/CNY : 澳元/人民币

- CAD/CNY : 加元/人民币

- CHF/CNY : 瑞士法郎/人民币

- CNY/AED : 人民币/阿联酋迪拉姆

- CNY/DKK : 人民币/丹麦克朗

- CNY/HUF : 人民币/匈牙利福林

- CNY/KRW : 人民币/韩元

- CNY/MOP : 人民币/澳门元

- CNY/MXN : 人民币/墨西哥比索

- CNY/MYR : 人民币/马来西亚林吉特

- CNY/NOK : 人民币/挪威克朗

- CNY/PLN : 人民币/波兰兹罗提

- CNY/RUB : 人民币/俄罗斯卢布

- CNY/SAR : 人民币/沙特里亚尔

- CNY/SEK : 人民币/瑞典克朗

- CNY/THB : 人民币/泰铢

- CNY/TRY : 人民币/土耳其里拉

- CNY/ZAR : 人民币/南非兰特

- EUR/CNY : 欧元/人民币

- GBP/CNY : 英镑/人民币

- HKD/CNY : 港元/人民币

- NZD/CNY : 新西兰元/人民币

- SGD/CNY : 新加坡元/人民币

- USD/CNY : 美元/人民币


**`tenor`** — `str`

期限，默认是spot。可选字段包括：
spot, forward_3m, forward_6m

## 返回

pandas.DataFrame
index为date，columns为货币对，value为对应期限的值。

## 示例

```pycon
>>> econ.get_cny_reference_rate(20260803, 20260803, fields=['100JPY/CNY', 'EUR/CNY'], tenor="forward_6m")
currency_pair  EUR/CNY  100JPY/CNY
date
2026-08-03       7.739      4.3222
```
