# fund.get_financials

<a id="rqdata-API-fund-get_financials"></a>
<a id="rqdata-API-fund-get_financials-params"></a>
<a id="rqdata-API-fund-get_financials-return"></a>
<a id="rqdata-API-fund-get_financials-example"></a>

模块：基金。来源：`rqdatac_fund/api.py` 中的 `get_financials`（第 2346 行）。

相关资料：[行情与市场数据口径](../../market-data-conventions.md)

Python 使用本接口需安装 `rqdatac_fund` 扩展包。CLI 无需安装此 Python 扩展。

```python
fund.get_financials(order_book_ids, start_date=None, end_date=None, fields=None, market='cn')
```

获取基金财务信息

## 参数

**`order_book_ids`** — `str | list[str]`

基金代码

**`start_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

开始日期

**`end_date`** — `int | str | datetime.date | datetime.datetime | pandas.Timestamp, optional`

结束日期，start_date ,end_date 不传参数时默认返回所有数据

**`fields`** — `str | list[str], optional`

查询字段，可选字段见下方返回，默认返回所有字段

**`market`** — `str, optional`

默认是中国内地市场('cn') 。

## 返回

pandas.DataFrame
包含以下字段：

- cash_equivalent : float, 现金及现金等价物

- financial_asset_held_for_trading : float, 交易性金融资产

- dividend_receivable : float, 应收股利

- interest_receivable : float, 应收利息

- deferred_income_tax_assets : float, 递延所得税资产

- other_accts_receivable : float, 其他应收账款

- accts_receivable : float, 应收账款

- other_assets : float, 其他资产

- deferred_expense : float, 待摊费用

- total_asset : float, 总资产

- financial_liabilities : float, 交易性金融负债

- redemption_money_payable : float, 应付赎回款

- redemption_fee_payable : float, 应付赎回费

- management_fee_payable : float, 应付管理人报酬

- trust_fee_payable : float, 应付托管费

- sales_fee_payable : float, 应付销售服务费

- transaction_fee_payable : float, 应付交易费用

- tax_payable : float, 应交税费

- interest_payable : float, 应付利息

- profit_payable : float, 应付利润

- deferred_income_tax_liabilities : float, 递延所得税负债

- accts_payable : float, 应付帐款

- other_accts_payable : float, 其他应付款

- other_liabilities : float, 其他负债

- total_liabilities : float, 负债合计

- paid_in_capital : float, 实收基金

- undistributed_profit : float, 未分配利润

- other_equity : float, 其他权益

- total_equity : float, 总权益

- total_equity_and_liabilities : float, 负债和所有者权益合计

- leverage : float, 杠杆率

- stock_cost : float, 股票买入成本

- stock_income : float, 股票买入收入

- info_date : pandas.Timestamp, 报告/公告日期

## 示例

```pycon
>>> fund.get_financials('000001','20190101','20191231',fields=['total_asset','total_equity','leverage','stock_cost','stock_income'])
leverage stock_cost stock_income total_asset total_equity
order_book_id date
000001 2019-06-30 1.007034 6.082403e+09 6.246101e+09 4.747522e+09 4.714361e+09
2019-12-31 1.010894 1.364662e+10 1.378563e+10 4.648447e+09 4.598352e+09
...
```
