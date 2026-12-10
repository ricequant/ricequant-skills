# 宏观与财务因子清单

随 Skill 发布的官方字段表快照。检索时用 rg/grep，只读取命中的记录，不一次性加载整个文件。每条记录保留原始工作表和行号；原始 Excel 一并保存。

## 可检索文件

| 清单 | 条目数 | 内容 |
| --- | ---: | --- |
| [宏观因子](macro-factors.jsonl) | 4006 | 官方宏观指标完整名称，可按中文关键词检索 |
| [财务因子与基础字段](financial-factors.jsonl) | 627 | 三大表基础字段，以及估值、经营、现金流、财务、增长衍生指标；保留名称、说明和原表公式 |

```bash
rg -F -- '国内生产总值' "<SKILL_DIR>/references/factors/macro-factors.jsonl"
rg -F -- '净资产收益率' "<SKILL_DIR>/references/factors/financial-factors.jsonl"
rg -F -- 'pe_ratio_ttm' "<SKILL_DIR>/references/factors/financial-factors.jsonl"
```

宏观记录的 `factor` 是原始中文指标名称；财务记录的 `factor` 是英文 API 字段名。财务字段还带 `category` 分类，适用时包含 `name`、`description`、`formula`。候选字段应结合其说明和 [财务口径](../financial-conventions.md) 确认，不靠关键词命中就直接认定含义。

## get_factor 因子目录

- [A 股因子目录](get-factor-cn.md)：财务衍生指标、技术指标、Alpha101/191 入口和 Fama–French 指标。
- [港股因子目录](get-factor-hk.md)：基础会计科目和港股财务衍生指标。

以上目录保留官网的字段释义与公式。API 页面只说明调用方式；按名称检索时优先使用 JSONL，超出 JSONL 覆盖范围时查对应目录。

## PIT 财务报表字段目录

- [A 股三大报表字段](pit-financials-cn.md)：利润表、资产负债表和现金流量表。
- [港股三大报表字段](pit-financials-hk.md)：按会计准则、公司类型和报表类别分组。

供 `get_pit_financials_ex` 的 `fields` 参数选取字段；适用范围按对应市场目录确认，不能把 A 股和港股字段混用。

## 一致预期指标字段

[一致预期字段目录](consensus-fields.md)集中保存个股一致预期、盈利预测、目标价、分析师动能指标及超/低预期类别代码，按接口分类。各接口固定返回结构和调用方式保留在对应 API 文档中。

## 财务覆盖范围

| 分类 | 条目数 |
| --- | ---: |
| 利润表 | 91 |
| 资产负债表 | 151 |
| 现金流量表 | 70 |
| 估值有关指标 | 38 |
| 经营衍生指标 | 94 |
| 现金流衍生指标 | 26 |
| 财务衍生指标 | 124 |
| 增长衍生指标 | 33 |

这些是官方 Excel 中列出的基础字段和衍生指标，**不是 get_all_factor_names 返回的全部字段展开结果**：没有额外生成各基础字段的 `_mrq_n`、`_ttm_n`、`_lyr_n` 组合，也不包含技术指标、alpha101/191。需要确切可用字段时，可通过 CLI 的 `call get_all_factor_names` 核实；不因字段命名规则自行假设字段存在。

宏观清单来自 [econ.get_factors](../api/macro-economy/econ.get_factors.md) 文档所附官方文件；该接口原文档标记为即将废弃，当前仍保留调用说明。清单不代表每个指标在所有宏观 API 中均可使用，需核对具体接口。

## 原始下载文件

- [宏观因子表](source/macro-factors.xlsx)
- [衍生财务指标：五个工作表](source/financial-factors.xlsx)
- [利润表字段](source/income-statement.xlsx)
- [资产负债表字段](source/balance-sheet.xlsx)
- [现金流量表字段](source/cash-flow-statement.xlsx)

[来源、文件哈希和数量清单](manifest.json) 记录官方 URL 及原表 SHA-256。维护者下载后用仓库 `tools/build_rqdata_factor_lists.py` 提取 JSONL，随 Skill 一起审查和发布；用户使用时不下载、不转换 Excel。
