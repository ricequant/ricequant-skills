# futures.get_member_rank

<a id="rqdata-API-futures-get_member_rank"></a>
<a id="rqdata-API-futures-get_member_rank-params"></a>
<a id="rqdata-API-futures-get_member_rank-return"></a>
<a id="rqdata-API-futures-get_member_rank-example"></a>

模块：期货。来源：`rqdatac/services/future.py` 中的 `get_member_rank`（第 204 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md) · [期货口径](../../futures-conventions.md)

```python
futures.get_member_rank(obj, trading_date=None, rank_by='volume', **kwargs)
```

获取期货一个或多个合约、品种的会员排名数据。

上期所、中金所的品种排名是米筐通过交易所的合约层级数据加总计算得到的。
由于交易所的合约数据并不涵盖交易不活跃合约，因而品种层级的排名数据仅供参考。

## 参数

**`obj`** — `str | list[str]`

期货的具体合约或品种，或组成的列表

**`trading_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

查询日期，默认为当日；传入 start_date 或 end_date 时忽略该参数

**`rank_by`** — `str, optional`

排名依据，默认为 volume
volume - 交易量统计排名，long - 持买仓量统计排名，short - 持卖仓量统计排名

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期。需要传入该参数时，必须打上'start_date='字样

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期。需要传入该参数时，必须打上'end_date='字样

## 返回

pandas.DataFrame
包含字段：

- commodity_id : str - 期货品种代码或期货合约代码

- member_name : str - 期货商名称

- rank : int - 排名

- volume : float - 交易量或持仓量视乎参数 rank_by 的设定

- volume_change : float - 交易量或持仓量较之前的变动

## 示例

获取期货合约为标的的会员排名：

```pycon
>>> futures.get_member_rank('A1901',trading_date=20180910,rank_by='short')
              commodity_id  member_name     rank    volume  volume_change
trading_date
2018-09-10  A1901        国投安信            1       20143      5065
2018-09-10  A1901        五矿经易            2       14909      4465
2018-09-10  A1901        华安期货            3       9360       3464
2018-09-10  A1901        国泰君安            4       7915       -26
2018-09-10  A1901        永安期货            5       6683       998
2018-09-10  A1901        中信期货            6       6587       -583
2018-09-10  A1901        华泰期货            7       5918       -430
2018-09-10  A1901        东证期货            8       5075       1837
2018-09-10  A1901        中国国际            9       4792       2169
2018-09-10  A1901        国富期货            10            4632         -213
2018-09-10  A1901        浙商期货            11            4160         -513
2018-09-10  A1901        新湖期货            12            3960         119
2018-09-10  A1901        中金期货            13            3868         -25
2018-09-10  A1901        光大期货            14            3694         2566
2018-09-10  A1901        摩根大通            15            3644         0
2018-09-10  A1901        银河期货            16            3173         559
2018-09-10  A1901        兴证期货            17            3151         -251
2018-09-10  A1901        方正中期            18            2206         146
2018-09-10  A1901        一德期货            19            2017         838
2018-09-10  A1901        南华期货            20            1949         -190
```
