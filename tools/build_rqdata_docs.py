#!/usr/bin/env python3
"""Build bundled API Markdown from explicitly selected SDK source docstrings.

Standard library only. Parses source with AST; never imports, initializes or queries
rqdatac. Source roots are package directories containing __init__.py.
"""
import argparse
import ast
import copy
import doctest
import hashlib
import json
import re
import tempfile
import textwrap
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DEFAULT_SKILL = REPO / 'skills/basic/rqdata-python'
DEFAULT_CATALOG = Path(__file__).with_name('rqdata_api_catalog.json')
MODULES = {
    'generic-api': '通用行情、资产与交易日历', 'stock-mod': 'A 股财务与股票数据',
    'stock-hk': '港股', 'indices-mod': '指数与场内 ETF', 'fund-mod': '基金',
    'futures-mod': '期货', 'options-mod': '期权', 'convertible-mod': '可转债',
    'macro-economy': '宏观经济', 'alternative-data': '一致预期、新闻与 ESG',
    'risk-factors-mod': '风险因子 API', 'ricequant-index': '米筐特色指数 API',
    'spot-goods': '现货', 'repo': '回购与同业利率', 'manual': '账户信息与配额',
}
LABELS = {'market-data-conventions.md': '行情与市场数据口径',
          'market-data-fields.md': 'Bar/Tick 行情字段',
          'financial-conventions.md': '财务指标口径',
          'futures-conventions.md': '期货口径', 'options-conventions.md': '期权口径',
          'factors/index.md': '宏观与财务因子清单',
          'factors/get-factor-cn.md': 'A 股因子目录', 'factors/get-factor-hk.md': '港股因子目录',
          'factors/pit-financials-cn.md': 'A 股 PIT 财务字段', 'factors/pit-financials-hk.md': '港股 PIT 财务字段',
          'factors/consensus-fields.md': '一致预期指标字段'}
MARKET_APIS = {'get_price','get_ticks','get_live_ticks','current_snapshot','current_minute',
               'get_open_auction_info','futures.get_dominant_price','futures.get_exchange_daily'}
CONSENSUS_CATALOG_APIS = {'consensus.get_comp_indicators','consensus.get_indicator',
                        'consensus.get_price','consensus.get_expect_prob','consensus.get_analyst_momentum'}
SECTION = re.compile(r'^([A-Z][A-Za-z ]+)\n-{3,}\s*$', re.M)
SECTION_LABELS = {'Parameters':'参数','Returns':'返回','Examples':'示例','Notes':'说明',
                  'Raises':'异常','Warns':'警告','See Also':'相关接口','Attributes':'属性'}


def atomic_write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile('w',encoding='utf-8',dir=path.parent,delete=False) as stream:
        temporary = Path(stream.name)
        stream.write(content)
    try:
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def related(entry):
    module, name = entry['module'], entry['name']
    result = []
    if module in {'generic-api','stock-hk','indices-mod','fund-mod','futures-mod','options-mod','convertible-mod','ricequant-index','spot-goods'}:
        result.append('market-data-conventions.md')
    if name in MARKET_APIS:
        result.append('market-data-fields.md')
    if module == 'futures-mod': result.append('futures-conventions.md')
    if module == 'options-mod': result.append('options-conventions.md')
    if module in {'stock-mod','stock-hk'} and any(x in name for x in ('financial','factor','performance','forecast')):
        result.append('financial-conventions.md')
    if name in {'get_factor','get_all_factor_names','get_pit_financials_ex','econ.get_factors'}:
        result.append('factors/index.md')
    if name in {'get_factor','get_pit_financials_ex'}:
        prefix = 'get-factor' if name == 'get_factor' else 'pit-financials'
        result.append(f'factors/{prefix}-{"hk" if module == "stock-hk" else "cn"}.md')
    if name in CONSENSUS_CATALOG_APIS:
        result.append('factors/consensus-fields.md')
    return result


def find_symbol(tree, symbol):
    node = tree
    for part in symbol.split('.'):
        node = next((n for n in node.body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)) and n.name == part), None)
        if node is None: raise ValueError(f'Source symbol not found: {symbol}')
    if not isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)):
        raise ValueError(f'Expected API function: {symbol}')
    return node


def api_is_deprecated(node):
    """Recognize API-level markers, never parameter/field deprecations."""
    for decorator in node.decorator_list:
        target = decorator.func if isinstance(decorator, ast.Call) else decorator
        if ast.unparse(target).split('.')[-1] == 'deprecated':
            return True
    doc = ast.get_docstring(node) or ''
    matches = list(SECTION.finditer(doc))
    preamble = doc[:matches[0].start()] if matches else doc
    if re.search(r'^\.\.\s+deprecated::|^.*(?:接口|API|函数).*(?:已废弃|即将废弃|弃用)|^.*\bis deprecated\b', preamble, re.M | re.I):
        return True
    # Legacy wrappers announce the API name itself in a warning message.
    # Conditional warnings about expect_df, fields or old symbols do not match.
    pattern = r"['\"]?" + re.escape(node.name) + r"['\"]?\s+(?:is|will be)\s+deprecated\b"
    for statement in node.body:
        if isinstance(statement, (ast.Assign, ast.AnnAssign)):
            value = statement.value
            if isinstance(value, ast.Constant) and isinstance(value.value, str) and re.search(pattern, value.value, re.I):
                return True
    return False


def deprecated_aliases(tree):
    """Find legacy exports wrapping a current function with deprecated(...)."""
    result = {}
    def replacement(message):
        match = re.search(r'(?:please\s+)?use\s+([\w.]+)\s+instead', message, re.I)
        return match[1] if match else None
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and api_is_deprecated(node):
            messages = [n.value.value for n in node.body if isinstance(n, (ast.Assign, ast.AnnAssign))
                        and isinstance(n.value, ast.Constant) and isinstance(n.value.value, str)]
            result[node.name] = next((replacement(m) for m in messages if replacement(m)), None)
        if not isinstance(node, ast.Expr) or not isinstance(node.value, ast.Call):
            continue
        call = node.value
        if ast.unparse(call.func).split('.')[-1] != 'export_as_api' or not call.args:
            continue
        wrapped = call.args[0]
        if not isinstance(wrapped, ast.Call) or ast.unparse(wrapped.func).split('.')[-1] != 'deprecated':
            continue
        name = next((k.value.value for k in call.keywords if k.arg == 'name' and isinstance(k.value, ast.Constant)), None)
        message = next((k.value.value for k in wrapped.keywords if k.arg == 'msg' and isinstance(k.value, ast.Constant)), '')
        if name:
            result[name] = replacement(message)
    return result


def public_signature(node, name):
    args = copy.deepcopy(node.args)
    # Hidden compatibility parameters remain in SDK implementation but not user docs.
    hidden = {'expect_df'} | ({'adjusted'} if name.removeprefix('rqdatac.') == 'get_dividend' else set())
    positional = args.posonlyargs + args.args
    defaults = [None]*(len(positional)-len(args.defaults)) + args.defaults
    pairs = [(a,d) for a,d in zip(positional,defaults) if a.arg not in hidden]
    posonly = {a.arg for a in args.posonlyargs}
    args.posonlyargs = [a for a,d in pairs if a.arg in posonly]
    args.args = [a for a,d in pairs if a.arg not in posonly]
    args.defaults = [d for a,d in pairs if d is not None]
    kwpairs = [(a,d) for a,d in zip(args.kwonlyargs,args.kw_defaults) if a.arg not in hidden]
    args.kwonlyargs = [a for a,d in kwpairs]
    args.kw_defaults = [d for a,d in kwpairs]
    return ast.unparse(args)


def examples_markdown(body):
    output = []
    for part in doctest.DocTestParser().parse(body):
        if isinstance(part,str):
            if part.strip(): output.append(textwrap.dedent(part).strip())
        else:
            source = part.source.rstrip('\n').splitlines()
            code = '\n'.join(('>>> ' if i == 0 else '... ') + line for i,line in enumerate(source))
            if part.want: code += '\n' + part.want.rstrip('\n')
            output.append('```pycon\n' + code + '\n```')
    return '\n\n'.join(output)


def section_markdown(body, parameter=False):
    lines = body.strip('\n').splitlines()
    output=[]
    for line in lines:
        if parameter and line and not line[0].isspace():
            m = re.match(r'^([*\w][\w*, ]*)\s*:\s*(.*)$',line)
            if m:
                output.append('\n**`'+m[1].strip()+'`** — `'+m[2]+'`\n')
                continue
        output.append(line[4:] if line.startswith('    ') else line)
    result = '\n'.join(output).strip()
    return re.sub(r'(?m)(?<=\S)\n(?=- )', '\n\n', result)


def render_docstring(doc, destination, aliases=None):
    # References to deprecated public aliases should point to their current names.
    for old, new in (aliases or {}).items():
        if new:
            doc = re.sub(r'(?<![\w.])(rqdatac\.)?' + re.escape(old) + r'(?![\w])',
                         lambda m: (m[1] or '') + new, doc)
    # Source docstrings deliberately reference shared files by filename for Python help().
    doc = doc.replace('独立文档《Bar/Tick 行情字段》（market-data-fields.md）',
                      '[Bar/Tick 行情字段](../../market-data-fields.md)')
    matches = list(SECTION.finditer(doc))
    preamble = doc[:matches[0].start()] if matches else doc
    # Preserve legacy Sphinx param/return text without displaying it as markup syntax.
    preamble = re.sub(r'^:param\s+(\w+)\s*:\s*', r'\n**`\1`**：', preamble, flags=re.M)
    preamble = re.sub(r'^:returns?\s*:?\s*', '\n返回：', preamble, flags=re.M)
    output = [preamble.strip()]
    for i,m in enumerate(matches):
        end = matches[i+1].start() if i+1 < len(matches) else len(doc)
        body = doc[m.end():end].strip('\n')
        label = SECTION_LABELS.get(m[1],m[1])
        rendered = examples_markdown(body) if m[1]=='Examples' else section_markdown(body,m[1] in {'Parameters','Attributes'})
        output.append('## '+label+'\n\n'+rendered)
    result = '\n\n'.join(output).strip()+'\n'
    # Relocate official downloadable factor sheets to the bundled copies.
    downloads = {'econ_get_factors.xlsx':'macro-factors.xlsx','衍生财务指标.xlsx':'financial-factors.xlsx',
                 '利润表.xlsx':'income-statement.xlsx','资产负债表.xlsx':'balance-sheet.xlsx','现金流量表.xlsx':'cash-flow-statement.xlsx'}
    for filename, local in downloads.items():
        result = result.replace('https://assets.ricequant.com/vendor/rqdata/'+filename,'../../factors/source/'+local)
    return result


def load_catalog(path):
    data = json.loads(Path(path).read_text())
    entries = data['apis']
    seen=set()
    for e in entries:
        if e['name'] in data.get('excluded_apis', {}):
            raise ValueError('Deprecated API excluded from catalog: '+e['name'])
        if e['module'] not in MODULES: raise ValueError('Unknown module: '+e['module'])
        key=e['module'],e['name']
        if key in seen: raise ValueError(f'Duplicate API: {key}')
        seen.add(key)
        if e['name'].startswith(('fenji.','xueqiu.')) or 'MarketDataClient' in e['name']:
            raise ValueError('API excluded from scope: '+e['name'])
        path = Path(e['source'])
        if path.is_absolute() or '..' in path.parts: raise ValueError('Invalid source path')
    return entries


def build(roots, skill=DEFAULT_SKILL, catalog=DEFAULT_CATALOG):
    entries = load_catalog(catalog)
    refs = Path(skill)/'references'
    roots = {k:Path(v).resolve() for k,v in roots.items()}
    missing = {e['package'] for e in entries} - roots.keys()
    if missing: raise ValueError(f'Missing source packages: {sorted(missing)}')
    outputs, pages, cache, sources, aliases = {}, [], {}, {}, {}
    for e in entries:
        root = roots[e['package']]
        source = (root/e['source']).resolve()
        if not source.is_relative_to(root): raise ValueError('Source outside package root')
        key = e['package']+'/'+e['source']
        if key not in cache:
            data = source.read_bytes()
            cache[key] = ast.parse(data, filename=key)
            sources[key] = hashlib.sha256(data).hexdigest()
            aliases.update(deprecated_aliases(cache[key]))
    # Resolve, render and validate every input before touching shipped files.
    for e in entries:
        root = roots[e['package']]
        source = (root/e['source']).resolve()
        if not source.is_relative_to(root): raise ValueError('Source outside package root')
        key=e['package']+'/'+e['source']
        node = find_symbol(cache[key], e['symbol'])
        if api_is_deprecated(node):
            raise ValueError('Deprecated API must be removed from catalog: '+e['name'])
        public_name = e.get('callable', e['name']).removeprefix('rqdatac.')
        if public_name in aliases:
            raise ValueError('Deprecated public alias must be removed from catalog: '+public_name)
        doc = ast.get_docstring(node) or ''
        if not doc.strip(): raise ValueError(f'Empty docstring: {e["name"]}')
        if 'expect_df' in doc: raise ValueError(f'Compatibility parameter left in docstring: {e["name"]}')
        destination = f'api/{e["module"]}/{e["name"].lower()}.md'
        parameters = public_signature(node,e['name'])
        signature = e.get('callable', e['name'])+'('+parameters+')'
        ast.parse('def _signature('+parameters+'):\n    pass')
        links = related(e)
        for link in links:
            if not (refs/link).is_file(): raise ValueError(f'Missing shared reference for {e["name"]}: {link}')
        summary = doc.splitlines()[0].strip()
        package_note = ''
        if e['package'] != 'rqdatac':
            package_note = f'Python 使用本接口需安装 `{e["package"]}` 扩展包。CLI 无需安装此 Python 扩展。\n\n'
        market_note = '港股查询须显式传入 `market=\'hk\'`；下方签名保留源码默认值。\n\n' if e['module']=='stock-hk' and any(a.arg=='market' for a in node.args.args) else ''
        anchors = ''.join(f'<a id="{a}"></a>\n' for a in e.get('anchors',[]))
        related_text = '相关资料：'+' · '.join(f'[{LABELS[p]}](../../{p})' for p in links)+'\n\n' if links else ''
        notice = e.get('notice', '')
        notice = notice+'\n\n' if notice else ''
        outputs[destination] = (f'# {e["name"]}\n\n'+anchors+f'\n模块：{MODULES[e["module"]]}。来源：`{key}` 中的 `{e["symbol"]}`（第 {node.lineno} 行）。\n\n'
                                +related_text+notice+package_note+market_note+'```python\n'+signature+'\n```\n\n'+render_docstring(doc,destination,aliases))
        pages.append({**e,'path':destination,'description':summary,'signature':signature,'line':node.lineno,
                      'end_line':node.end_lineno,'source_sha256':sources[key],
                      'docstring_sha256':hashlib.sha256(doc.encode()).hexdigest(),'topics':links})
    index='# Python API 索引\n\n由 SDK 源码签名和 docstring 离线生成，随 Skill 发布；使用时无需初始化或下载。\n\n'
    for module,label in MODULES.items():
        subset=[p for p in pages if p['module']==module]
        if not subset: continue
        index+=f'## {label}\n\n[模块索引](api/{module}/index.md)（{len(subset)} 个接口）\n\n| API | 用途 |\n| --- | --- |\n'
        module_index=f'# {label}\n\n[全部 API](../../api-index.md)\n\n| API | 用途 |\n| --- | --- |\n'
        for p in subset:
            desc=p['description'].replace('|','\\|')
            index+=f'| [{p["name"]}]({p["path"]}) | {desc} |\n'
            module_index+=f'| [{p["name"]}]({Path(p["path"]).name}) | {desc} |\n'
        outputs[f'api/{module}/index.md']=module_index
        index+='\n'
    manifest={'format':2,'builder':'tools/build_rqdata_docs.py','source_kind':'python_ast_docstrings',
              'catalog_sha256':hashlib.sha256(Path(catalog).read_bytes()).hexdigest(),
              'source_hashes':sources,'api_count':len(pages),'apis':pages}
    outputs['api-index.md']=index.rstrip()+'\n'
    outputs['api-manifest.json']=json.dumps(manifest,ensure_ascii=False,indent=2)+'\n'
    for relative,content in outputs.items(): atomic_write(refs/relative,content)
    if (refs/'api').exists():
        for path in (refs/'api').rglob('*.md'):
            if path.relative_to(refs).as_posix() not in outputs: path.unlink()
    return manifest


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--package',action='append',default=[],metavar='NAME=PATH',help='Source package directory; repeat for core and extensions')
    parser.add_argument('--catalog',type=Path,default=DEFAULT_CATALOG)
    parser.add_argument('--skill-dir',type=Path,default=DEFAULT_SKILL)
    args=parser.parse_args(argv)
    roots={}
    for value in args.package:
        name,sep,path=value.partition('=')
        if not sep or not name or not path: parser.error('--package expects NAME=PATH')
        if name in roots: parser.error('Duplicate package: '+name)
        roots[name]=Path(path).expanduser()
    result=build(roots,args.skill_dir,args.catalog)
    print(f'Generated {result["api_count"]} API documents from {len(result["source_hashes"])} Python source files.')


if __name__=='__main__': main()
