# id_convert

<a id="rqdata-API-id_convert"></a>
<a id="rqdata-API-id_convert-params"></a>
<a id="rqdata-API-id_convert-return"></a>
<a id="rqdata-API-id_convert-example"></a>

模块：通用行情、资产与交易日历。来源：`rqdatac/services/basic.py` 中的 `id_convert`（第 1203 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

```python
id_convert(order_book_ids, to=None)
```

将交易所和其他平台的股票代码转换成米筐的标准合约代码，目前仅支持 A 股、期货和期权代码转换。

例如, 支持转换类型包括 000001.SZ, 000001SZ, SZ000001 转换为 000001.XSHE

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码(来自米筐或交易所或其他平台)

**`to`** — `str, optional`

'normal'：由米筐代码转化为交易所和其他平台的代码
不填：由交易所和其他平台的代码转化为米筐代码

## 返回

str | list[str]
传入一个 order_book_ids，函数会返回一个标准化合约代码字符串。
传入一个 order_book_ids 列表，函数会返回一个标准化合约代码字符串 list。

## 示例

获取其他平台标准合约代码:

```pycon
>>> id_convert('000001.XSHE', to='normal')
'000001.SZ'
```

获取多个股票的米筐标准合约代码:

```pycon
>>> id_convert(['000001.SZ', '000935.SH'])
['000001.XSHE', '000935.XSHG']
```
