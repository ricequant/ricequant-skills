# sector

<a id="rqdata-API-sector"></a>
<a id="rqdata-API-sector-params"></a>
<a id="rqdata-API-sector-category"></a>
<a id="rqdata-API-sector-return"></a>
<a id="rqdata-API-sector-example"></a>

模块：A 股财务与股票数据。来源：`rqdatac/services/basic.py` 中的 `sector`（第 1783 行）。

```python
sector(code, market='cn')
```

获得属于某一板块的所有股票列表。

## 参数

**`code`** — `str or sector_code items`

板块名称或板块代码。例如，能源板块可填写'Energy'、'能源'或 sector_code.Energy

- Energy : 中文板块名称：能源；英文板块名称：energy

- Materials : 中文板块名称：原材料；英文板块名称：materials

- ConsumerDiscretionary : 中文板块名称：非必需消费品；英文板块名称：consumer discretionary

- ConsumerStaples : 中文板块名称：必需消费品；英文板块名称：consumer staples

- HealthCare : 中文板块名称：医疗保健；英文板块名称：health care

- Financials : 中文板块名称：金融；英文板块名称：financials

- RealEstate : 中文板块名称：房地产；英文板块名称：real estate

- InformationTechnology : 中文板块名称：信息技术；英文板块名称：information technology

- TelecommunicationServices : 中文板块名称：电信服务；英文板块名称：telecommunication services

- Utilities : 中文板块名称：公共服务；英文板块名称：utilities

- Industrials : 中文板块名称：工业；英文板块名称：industrials


**`market`** — `str, optional`

默认是中国市场('cn')，目前仅支持中国市场。

## 返回

list
属于该板块的股票 order_book_id list.

## 示例

```pycon
>>> sector('Energy')
['300023.XSHE', '000571.XSHE', '600997.XSHG', '601798.XSHG', '603568.XSHG', .....]
```

```pycon
>>> sector(sector_code.Energy)
['300023.XSHE', '000571.XSHE', '600997.XSHG', '601798.XSHG', '603568.XSHG', .....]
```
