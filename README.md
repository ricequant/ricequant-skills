# ricequant-skills

RiceQuant 开发的量化数据查询与研究分析 Skills，适用于 Hermes 等支持 Skill 的 AI Agent。

## 目录结构

```
skills/
├── basic/
│   ├── ricequant/            # Ricequant 平台通用文档查询
│   ├── rqdata-python/        # RQData Python API 查询技能
│   └── rqams/                # RQAMS API统一入口，包含 CLI 与 Python SDK
└── research/                 # 股票研究报告技能（依赖 RQData CLI）
    ├── catalyst-calendar/    # 催化剂日历
    ├── earnings-analysis/    # 财报分析
    ├── earnings-preview/     # 财报预览
    ├── idea-generation/      # 投资创意生成
    ├── initiating-coverage/  # 首次覆盖研究
    ├── morning-note/         # 晨会纪要
    ├── report-renderer/      # HTML 报告渲染
    ├── sector-overview/      # 行业概览
    └── thesis-tracker/       # 投资论文跟踪
```

## Skills

### Basic

#### `ricequant`

Ricequant 平台通用文档查询工具。通过在线文档自动检索，覆盖以下组件：

| 组件 | 说明 |
|---|---|
| RQAlphaPlus | 回测框架——参数配置、交易接口、数据查询接口 |
| RQData | 数据 API——A 股、港股、期货、期权、指数、基金、可转债 |
| RQFactor | 因子计算——内置因子、内置算子、自定义算子 |
| RQOptimizer | 优化器——选股 API、投资组合优化 |
| RQPAttr | 归因分析——Brinson 行业归因、因子归因 |
| RQSDK | 本地开发套件——环境配置、组件集成 |
| RQAMS / RQAMSC | 资产管理系统与 Python SDK——产品、工作空间、交易流水、估值表、持仓、分析与自动化接口 |

**注意：** 需联网访问 `ricequant.com` 文档。`document-index.txt` 未列出 RQAMS，查询 RQAMS / RQAMSC 时需直接访问 `https://www.ricequant.com/doc/rqams/` 或 `https://www.ricequant.com/doc/rqamsc/`。

---

#### `rqdata-python`

RQData 查询与脚本分析。简单一次性查询优先 rqdata-cli，可通过 call 调用服务端 API；脚本、多接口组合及 pandas 分析使用 rqdatac。每个 Python API 的静态文档随 Skill 发布，按模块区分同名接口；查文档无需初始化、下载或生成缓存。稳定口径另行集中维护。

**前置要求：** 查文档不要求 rqdatac 或许可证；CLI 查询需可用的 rqdata 命令；Python 脚本需在选定解释器中安装 rqdatac。沿用 RQDATAC2_CONF / RQDATAC_CONF，不进行例行登录检查。

---

#### `rqams`

RQAMS API统一入口。常规产品、工作空间、交易流水、估值表、持仓报表、模拟交易、对账、报表和分析任务优先使用 `rqamsc` CLI；需要自定义 Python 脚本、多 API 组合、本地环境诊断或 CLI 未覆盖接口时使用 `rqamsc-python`。

**前置要求：** CLI 路径需可用的 `rqamsc` 命令，CLI 文档缓存由 `skills/basic/rqams/rqams-cli/scripts/init_skill.py` 从 GitHub 生成；Python 路径需可用的 `rqamsc` Python SDK，具体安装、升级和环境配置以 `skills/basic/rqams/rqamsc-python/` 下的专属文档为准。

---

### Research

> **注意：** 所有 research skills 依赖 **RQData CLI**（`rqdata` 命令行工具），请确保已正确安装并配置后再使用。
> RQData CLI github 仓库：https://github.com/ricequant/rqdata-cli
> RQData CLI 安装命令：`npm install -g @ricequant2026/rqdata-cli`

所有 research skills 均遵循三阶段流程：**数据采集 → 报告生成 → HTML 渲染**，输出专业可读的研究报告。

| Skill | 说明 |
|---|---|
| `catalyst-calendar` | 催化剂日历——追踪覆盖股票池未来 30 天的财报、分红、公告等重要事件 |
| `earnings-analysis` | 财报分析——财报披露后基于真实财务数据、市场预期和股价反应完成结构化复盘 |
| `earnings-preview` | 财报预览——财报发布前基于历史财务、一致预期和研报口径构建可追踪的预判框架 |
| `idea-generation` | 投资创意生成——系统化量化筛选，输出价值、成长、质量三类候选股 |
| `initiating-coverage` | 首次覆盖研究——基于财务、股权、交易、分红、可比公司等数据输出长篇结构化研究报告 |
| `morning-note` | 晨会纪要——汇总隔夜公告、财务更新、昨日股价表现与今日重点观察名单 |
| `report-renderer` | HTML 渲染——将其他 skill 生成的 Markdown 报告渲染为专业可浏览的 HTML 文档 |
| `sector-overview` | 行业概览——基于行业股票池与真实财务/估值/价格数据完成行业层面结构化分析 |
| `thesis-tracker` | 投资论文跟踪——系统化跟踪核心观点、关键支柱、催化剂和风险信号 |

## 示例输出

`research-example/` 目录包含各 research skill 的示例输出文件，可供参考。

## 维护 RQData 静态 API 文档

维护者从核心 SDK 和扩展包的源码签名、docstring 生成随 Skill 发布的 API 文件。生成器只使用 Python 标准库解析 AST，不导入 SDK、不初始化、不联网，终端用户无需运行：

```bash
python tools/build_rqdata_docs.py \
  --package rqdatac=/path/to/rqdata2/rqdatac/rqdatac \
  --package rqdatac_fund=/path/to/rqdata_fund/rqdatac_fund/rqdatac_fund \
  --package rqdatac_hk=/path/to/rqdata_hk/rqdatac_hk/rqdatac_hk \
  --package rqdatac_news=/path/to/rqdata_news/rqdatac_news/rqdatac_news \
  --package rqdatac_esg=/path/to/rqdata_esg/rqdatac_esg/rqdatac_esg
python -m unittest discover -s tests -p 'test_rqdata*.py'
```

路径指向包含 `__init__.py` 的包目录。`tools/rqdata_api_catalog.json` 明确收录的接口、模块、源码文件和函数符号，不自动扩充全部 SDK 导出。源码 docstring 改好后重新生成；新增接口时更新清单。WebSocket 订阅、雪球、分级基金及标记为 deprecated/即将废弃的 API 不在当前范围。官网已标记但源码尚未标记的废弃接口记入 `excluded_apis`；源码新增接口级 deprecated 标记时，生成器报错，维护者需先移出清单。参数或返回字段的 deprecated 标记不导致整个 API 被排除。

命名空间迁移前的旧入口也属于排除范围，例如 `get_consensus_indicator` → `consensus.get_indicator`、`get_future_contracts` → `futures.get_contracts`。生成器检查源码 `export_as_api(deprecated(...), name=...)` 别名声明，禁止将旧入口映射回底层新函数后误收录；正文中的旧别名引用按声明改为新名称，历史链接锚点仍保留。

当前明确保留 `econ.get_factors` 作为例外，并通过清单的 `notice` 在 API 页面注明原文档的“即将废弃”状态。

生成文件位于 `skills/basic/rqdata-python/references/api/`，入口为 `references/api-index.md`。`references/api-manifest.json` 记录源码路径、符号、行号、文件哈希及 docstring 哈希，不保存维护机器的绝对路径。所有源码和共享引用预检通过后才写入；缺包、缺函数、缺 docstring 或共享资料时报错，保留现有文档。签名保留源码默认值，港股页面另提示显式传入 `market='hk'`。按当前文档策略隐藏 `expect_df` 和核心 `get_dividend.adjusted` 兼容参数。

财务、期货、期权、行情口径及共享字段文件独立维护，API 生成不覆盖它们。`references/factors/` 中的大型因子、PIT 财务和一致预期指标目录继续单独保存，API 页面通过链接关联；Python 扩展包要求按源码所属包生成。旧官网 Markdown 不再作为 API 页面生成输入，`--source-dir` / `--fetch` 已移除。发布前审查 Git 差异并通过校验，再更新 Skill 版本；用户通过 Hermes 等宿主更新完整 Skill。

宏观、衍生财务指标和三大表字段的官方 Excel 保存在 Skill 的 `references/factors/source/`，检索版为同目录上级的 JSONL。更新原始文件后，维护者在安装了 openpyxl 的环境运行 `python tools/build_rqdata_factor_lists.py`；API 文档生成器只引用这些本地资料，不覆盖字段目录。转换工具只读原工作簿，终端用户不需要 openpyxl。
