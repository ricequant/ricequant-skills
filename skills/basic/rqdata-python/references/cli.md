# 一次性查询：rqdata-cli

命令名是 `rqdata`。使用应用提供的 CLI 或当前执行端已安装的版本，本 Skill 不自动安装。CLI 路径由宿主提供，不将某台开发机器的绝对路径写死在通用 Skill 中。

## 通用 call 命令

```bash
rqdata call --help
rqdata call all_instruments --payload '{"type":"CS","market":"cn"}' --format json
rqdata call get_trading_dates --payload '{"start_date":"20260101","end_date":"20260131","market":"cn"}' --format json
```

- 语法为 `rqdata call <method> --payload '<JSON对象>'`。`method` 使用 HTTP 服务端方法名，通常对应 Python 接口名（如 `all_instruments`、`futures.get_dominant`），不带导入前缀 `rqdatac.`；不能据此调用纯本地 Python 类或对象方法。
- 不受专用命令清单限制；没有 `stock ...` 等专用命令时，简单一次性查询仍可用 `call`，不必因此改写成 Python 脚本。服务端是否提供该方法、账户是否有权限，以实际接口为准。
- **call 原样传参**：不进行 API Schema 校验、日期转换或默认值注入。查 [本地 API 文档](api-index.md) 确认签名，再按 HTTP 接口需要组织 JSON；不能把 Python 对象或省略的专用命令参数假定为可直接使用。日期优先使用上例已明确的 `YYYYMMDD` 字符串，特殊格式按对应接口确认。
- **`get_price` 单次请求只查同一标的类型**：例如可以同时查多只股票。股票、ETF、指数等混合查询时，按标的类型拆成多次调用。此规则适用于 `rqdata call get_price` 和调用该接口的专用行情命令。
- `--payload` 可省略，默认 `{}`；即使无参数，也建议显式写 `{}` 以便复查。方法名通过位置参数传入，不放进 payload 的 `m` 字段；`method` 则可作为正常业务参数，不是调用 API 名称的字段。
- 输出格式可通过 `--format` 选择：`ndjson`（默认）、`json`、`csv` 或 `raw`。
- 通过程序执行时使用参数数组传递 JSON，不拼接 shell 命令，也不把凭证写入参数。
- 本地文档中的 `import rqdatac`、`rqdatac.init()`、安装 rqdatac_fund/news/esg 等要求只用于 Python SDK，不能照搬到 CLI 查询；CLI 使用自身认证，不需要初始化 SDK。
- 错误明确表示认证失败时，停止该查询并报告执行端的认证问题；不要改业务参数反复重试。HTTP 400 还可能表示参数或请求错误，应结合脱敏后的错误内容判断，不能仅凭状态码归为认证失败，也不能把请求失败当作数据为空。

资产代码表初始化统一使用 `call all_instruments`，显式传 `type` 和 `market`，不传 `date`，保留已退市合约；缓存流程见 [资产代码查询](common_asset_code_query.md)。

## 已注册的专用命令

已覆盖的任务也可使用现有专用命令：

```bash
rqdata schema list
rqdata stock cn price --schema
rqdata stock cn price --payload '{"order_book_ids":["000001.XSHE"],"start_date":"2024-01-02","end_date":"2024-01-05","frequency":"1d","fields":["close"],"adjust_type":"pre"}' --format json
```

专用命令的参数按自身 schema 填写；其默认值注入、日期处理与通用 `call` 不同。`call` 没有单个 API 的 `--schema`，查本地 API 文档而不是为此遍历专用命令树。示例使用 Bash/PowerShell 单引号，其他 shell 按实际规则引用。

## 配置与执行分工

- 沿用 `RQDATAC2_CONF` / `RQDATAC_CONF`，CLI 管理认证和 token 缓存；不在每次请求前执行登录或 `auth status`。
- 认证故障或用户明确要求时再检查状态；不在聊天中收集许可证。
- 多接口组合、批量循环、pandas 分析或可重复执行的研究脚本使用 rqdatac。只有服务端未提供所需调用或任务需要 Python 本地能力时，才因功能覆盖回退 Python；专用命令缺失本身不构成回退理由。

[CLI 官方仓库](https://github.com/ricequant/rqdata-cli) · [CLI 官方文档](https://www.ricequant.com/doc/rqdata/cli/manual)。
