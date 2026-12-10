# 执行环境与初始化

## 配置与排障

沿用实际执行进程中的 `RQDATAC2_CONF` / `RQDATAC_CONF`，让 CLI/SDK 自行选择配置；不解析、改写或回显值。已知配置可用时直接查询，不做例行登录检查。

认证或环境故障时才运行 `python "<SKILL_DIR>/scripts/inspect_env.py"`：仅报告解释器、rqdatac 是否可导入及两个配置变量是否设置，不导入 SDK、不联网、不输出凭证。存在性不代表配置有效。

终端可用而桌面不可用时先检查环境继承；远程/Docker 任务检查实际执行端。诊断输出先脱敏。

## Python 查询脚本

```python
import rqdatac

rqdatac.init()  # 读取已有配置；每个脚本进程初始化一次
# 按静态 API 文档执行查询、组合接口或 pandas 分析。
# 后续请求复用初始化，不在循环中重复 init()。
```

普通一次性查询优先 CLI。仅查文档或写代码无需登录；需要运行脚本时使用应用指定或项目已有的 Python，在独立进程执行。

## 文件与分发

- Skill 已携带 [静态 API 索引](api-index.md) 及接口文件，使用时不下载文档、不写入安装目录。
- rqdatac 和 rqdata-cli 由应用/用户环境提供，安装 Skill 本身不安装二者。
- [资产列表初始化脚本](../scripts/init_asset_list.py) 仅用 Python 标准库启动 rqdata-cli，生成或复用 JSONL；输出列表路径，由 Agent 使用 rg/grep 直接搜索。有效缓存不启动 CLI 或 SDK，不联网；不传日期，包含已退市合约。可写路径由初始化脚本按环境配置及系统用户缓存目录选择。
- 随包文档由维护者在仓库中生成并发布，终端用户通过宿主 Skill 更新机制取得新内容，不在会话中运行维护脚本。
- 所有辅助脚本使用同一分析解释器；远程执行时配置、辅助文件和依赖均需在执行端可用。

辅助文件：[环境检查](../scripts/inspect_env.py) · [资产列表初始化](../scripts/init_asset_list.py)。
