# futures.get_basis

<a id="rqdata-API-futures-get_basis"></a>
<a id="rqdata-API-futures-get_basis-params"></a>
<a id="rqdata-API-futures-get_basis-return"></a>
<a id="rqdata-API-futures-get_basis-example"></a>

模块：期货。来源：`rqdatac/services/future.py` 中的 `get_basis`（第 548 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [期货口径](../../futures-conventions.md)

```python
futures.get_basis(order_book_ids, start_date=None, end_date=None, fields=None, frequency='1d', dividend_adjusted=False, market='cn')
```

获取股指期货每日升贴水数据。

股指期货贴水指的是股指期货比股指现货低的情况，而当股指期货高于现货时，则称之升水。
**注意:** 接近到期日的年化升贴水率仅供参考，原因是在离到期日只有几天，分母特别小的情况下，计算出的年化升贴水率数值会失真，这时候看绝对升贴水更好。

## 参数

**`order_book_ids`** — `str | list[str]`

合约代码，可传入 order_book_id, order_book_id list

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，start_date ,end_date 不传参数时默认返回最近三个月的数据

**`fields`** — `str | list[str], optional`

查询字段，可选字段见下方返回，默认返回所有字段

**`frequency`** — `str, optional`

频率，支持/日/分钟/tick 级别的历史数据，默认为'1d'。
1d - 日线
1m - 分钟线
tick

**`dividend_adjusted`** — `bool, optional`

是否进行分红调整，默认为 False

**`market`** — `str, optional`

市场, 默认'cn'

## 返回

pandas.DataFrame
index 为 (order_book_id, date) ，包含以下字段：

- open : float - 开盘价

- high : float - 最高价

- low : float - 最低价

- close : float - 收盘价

- index : str - 指数合约

- close_index : float - 指数收盘价

- basis : float - 升贴水，等于期货合约收盘价- 对应指数收盘价

- basis_rate : float - 升贴水率(%)，（期货合约收盘价- 对应指数收盘价）*100/对应指数收盘价

- basis_annual_rate : float - 年化升贴水率（%), basis_rate *(250/合约到期剩余交易日）

- settlement : float - 结算价

- settle_basis : float - 升贴水，等于期货合约结算价- 对应指数收盘价

- settle_basis_rate : float - 升贴水率(%)，（期货合约结算价- 对应指数收盘价）*100/对应指数收盘价

- settle_basis_annual_rate : float - 年化升贴水率（%), settle_basis_rate*(250/合约到期剩余交易日）

## 示例

获取 IF2106 和 IH2106 的升贴水数据

```pycon
>>> futures.get_basis(['IF2106','IH2106'],'20210412','20210413')
                low open    high    basis   basis_rate      index   close   basis_annual_rate       close_index
order_book_id       date
IH2106      2021-04-12      3395.0  3438.0  3446.4  -64.2654        -1.848265       000016.XSHG     3412.8  -10.268142      3477.0654
        2021-04-13  3384.2  3430.2  3432.6  -61.4592        -1.775529       000016.XSHG     3400.0  -10.088231      3461.4592
IF2106      2021-04-12      4854.0  4938.2  4956.0  -81.7459        -1.652185       000300.XSHG     4866.0  -9.178804       4947.7459
        2021-04-13  4844.0  4891.2  4905.2  -74.2438        -1.503019       000300.XSHG     4865.4  -8.539882       4939.6438
```
