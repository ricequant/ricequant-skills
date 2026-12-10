# 资产列表与 rg 检索

基础代码格式见 [SKILL.md](../SKILL.md#合约代码格式)。已明确交易所和代码时直接规范化，不必下载整个列表；名称或代码含糊时再搜索。

## 初始化或刷新 JSONL 列表

[初始化脚本](../scripts/init_asset_list.py) 只负责调用 CLI、检查 24 小时有效期和安全替换列表，不实现搜索、排序或代码转换，也不导入或初始化 rqdatac。

```bash
python "<SKILL_DIR>/scripts/init_asset_list.py" -m cn -t CS
python "<SKILL_DIR>/scripts/init_asset_list.py" -m hk -t CS --refresh
```

将 `python`、`<SKILL_DIR>` 替换为宿主提供的解释器和实际技能路径。成功时 stdout **只输出列表绝对路径**；失败返回非零并在 stderr 给出提示。宿主有独立 CLI 路径时加 `--rqdata "/path/to/rqdata"`。不要在初始化失败后继续搜索旧文件并把结果当作最新数据。

脚本实际执行：

```bash
rqdata call all_instruments --payload '{"type":"CS","market":"cn"}' --format ndjson
```

- 每行一个完整资产对象，文件如 `cn_cs.jsonl`、`hk_cs.jsonl`，可直接用宿主的 grep 工具或 `rg` 检索。
- **不传 date，包含已退市合约**；不按 Active 状态过滤，保留 CLI 返回的上市/退市日期、类型及其他字段。仅明确要筛选某天可交易合约时才额外按日期查询。
- 有效列表直接复用，不启动 CLI、不登录、不联网。刷新失败时旧文件保留，不用不完整响应覆盖。
- 默认保存到用户可写的资产缓存目录；可用 `--cache-dir` 指定。旧 Markdown/缩进 JSON 格式不复用，首次通过 CLI 获取 JSONL。

## 用 rg 搜索

以下 `<列表路径>` 使用初始化脚本输出的真实路径。搜索直接读取文件，不再经过 Python：

```bash
# 名称子串
rg -F -- '茅台' "<列表路径>"
# 简称，忽略大小写
rg -i -F -- 'gzmt' "<列表路径>"
# 米筐完整代码
rg -F -- '600519.XSHG' "<列表路径>"
# 任一关键词
rg -F -e '茅台' -e '五粮液' -- "<列表路径>"
# 明确需要模式匹配时使用正则
rg -i -- 'gzmt|贵州.*茅台' "<列表路径>"
```

- 普通用户关键词优先 `-F`，避免正则元字符改变含义；用 `--` 分隔选项与搜索词。
- 没有 rg 时使用宿主 grep 工具或 `grep -F`/`grep -iF`；不需要安装 Python 搜索依赖。
- 整行搜索可能命中名称、代码或其他字段，逐条检查实际 `order_book_id`、名称、市场和类型，不把第一条当成精确匹配。
- rg 退出码 1 表示没有匹配，2 表示出错；不要混淆。遇到多个候选时按需求筛选，不做自定义相关度打分。
- 输入 `.SH`/`.SZ` 等外部后缀时，按 SKILL.md 规范为米筐代码后搜索。

历史合约可在完整列表中找到；判断某天是否有效仍需按该日筛选或核对属性。“包含历史合约”不等于“该日可交易资产池”。期货/期权另需确认到期月份与历史属性。
