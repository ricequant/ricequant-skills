"""Offline behavior checks for the static Skill and maintainer-only doc builder."""
import ast
import contextlib
import io
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

REPO = Path(__file__).resolve().parents[1]
SKILL = REPO / 'skills/basic/rqdata-python'
sys.path.insert(0, str(REPO / 'tools'))
sys.path.insert(0, str(SKILL / 'scripts'))
from build_rqdata_docs import build, public_signature, MODULES, api_is_deprecated, deprecated_aliases
from init_asset_list import AssetListError, ensure_asset_list, main as asset_main
from inspect_env import main as inspect_env

def outside_fences(content):
    fence = False
    output = []
    for line in content.splitlines():
        if re.match(r'^\s*(```|~~~)', line):
            fence = not fence
            continue
        if not fence:
            output.append(line)
    return '\n'.join(output)


class SourceDocsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.skill = self.root/'skill'
        self.package = self.root/'source'
        self.package.mkdir()
        self.refs = self.skill/'references'
        self.refs.mkdir(parents=True)
        (self.refs/'market-data-conventions.md').write_text('authored market rules')
        self.catalog = self.root/'catalog.json'
        self.entry = dict(module='generic-api',name='demo',callable='demo',package='rqdatac',source='api.py',symbol='demo',anchors=['old-api-anchor'])
        self.set_entries([self.entry])
        self.source = '''raise RuntimeError("must never import this source")
def decorator(function):
    return None

@decorator
def demo(order_book_ids, date=None, expect_df=True, *, fields=None, **kwargs):
    """查询测试数据。

    Parameters
    ----------
    order_book_ids : str
        合约代码。
    date : str, optional
        查询日期。
    fields : list[str], optional
        查询字段。

    Returns
    -------
    pandas.DataFrame | None
        以 order_book_id 为索引。
        - value : float, 数值。

    Examples
    --------
    展示两条结果：

    >>> demo('000001.XSHE')
                   value
    order_book_id
    000001.XSHE     1.0
    000002.XSHE     2.0
    ...
    """
    raise RuntimeError("must never query API")
'''
        (self.package/'api.py').write_text(self.source)

    def set_entries(self, entries):
        self.catalog.write_text(json.dumps({'format':1,'apis':entries}))

    def build_docs(self, roots=None):
        return build(roots or {'rqdatac':self.package},self.skill,self.catalog)

    def page(self, name='demo', module='generic-api'):
        return (self.refs/f'api/{module}/{name}.md').read_text()

    def snapshot(self):
        return {p.relative_to(self.refs):p.read_bytes() for p in self.refs.rglob('*') if p.is_file()}

    def test_source_signature_docstring_examples_and_provenance_without_import(self):
        manifest=self.build_docs()
        page=self.page()
        self.assertIn("demo(order_book_ids, date=None, *, fields=None, **kwargs)",page)
        self.assertNotIn('expect_df',page)
        self.assertIn('**`order_book_ids`**',page)
        self.assertIn('pandas.DataFrame | None',page)
        self.assertIn('- value : float, 数值。',page)
        self.assertIn("```pycon\n>>> demo('000001.XSHE')\n",page)
        self.assertIn('000002.XSHE     2.0\n...',page)
        self.assertIn('id="old-api-anchor"',page)
        self.assertNotIn('must never',page)
        self.assertEqual(manifest['source_hashes']['rqdatac/api.py'],hashlib.sha256((self.package/'api.py').read_bytes()).hexdigest())
        self.assertEqual(manifest['source_kind'],'python_ast_docstrings')
        self.assertNotIn(str(self.package),json.dumps(manifest))

    def test_market_scoped_pages_keep_actual_defaults_and_source_symbols(self):
        second={**self.entry,'module':'stock-hk','name':'demo_hk','callable':'hk.demo','symbol':'demo'}
        self.set_entries([self.entry,second])
        self.build_docs()
        self.assertIn('hk.demo(order_book_ids',self.page('demo_hk','stock-hk'))
        self.assertIn('demo(order_book_ids',self.page())

    def test_source_change_updates_docs_but_preserves_independent_references(self):
        self.build_docs()
        catalog = self.refs/'factors/consensus-fields.md'
        catalog.parent.mkdir()
        catalog.write_text('independent fields')
        (self.package/'api.py').write_text(self.source.replace('date=None','date="20250101"').replace('数值。','实际数值。'))
        result=self.build_docs()
        self.assertIn("date='20250101'",self.page())
        self.assertIn('实际数值。',self.page())
        self.assertEqual(catalog.read_text(),'independent fields')
        self.assertEqual(result['api_count'],1)

    def test_missing_package_source_or_docstring_preserves_old_payload(self):
        self.build_docs()
        before=self.snapshot()
        with self.assertRaisesRegex(ValueError,'Missing source packages'):
            build({'other':self.package},self.skill,self.catalog)
        self.assertEqual(before,self.snapshot())
        (self.package/'api.py').write_text('def demo():\n    pass\n')
        with self.assertRaisesRegex(ValueError,'Empty docstring'):
            self.build_docs()
        self.assertEqual(before,self.snapshot())
        (self.package/'api.py').unlink()
        with self.assertRaises(FileNotFoundError):
            self.build_docs()
        self.assertEqual(before,self.snapshot())

    def test_shared_reference_is_required_before_writing(self):
        self.build_docs()
        (self.refs/'market-data-conventions.md').unlink()
        before=self.snapshot()
        with self.assertRaisesRegex(ValueError,'Missing shared reference'):
            self.build_docs()
        self.assertEqual(before,self.snapshot())

    def test_rebuild_is_deterministic_and_removes_only_stale_generated_pages(self):
        first=self.build_docs()
        before=self.snapshot()
        self.assertEqual(first,self.build_docs())
        self.assertEqual(before,self.snapshot())
        stale=self.refs/'api/generic-api/stale.md'
        stale.write_text('old generated API')
        authored=self.refs/'factors/fields.md'
        authored.parent.mkdir()
        authored.write_text('maintained fields')
        self.build_docs()
        self.assertFalse(stale.exists())
        self.assertEqual(authored.read_text(),'maintained fields')

    def test_unsupported_scope_and_duplicate_mapping_are_rejected(self):
        for bad in [{**self.entry,'name':'xueqiu.demo'}, {**self.entry,'source':'../outside.py'}, {**self.entry,'module':'unknown'}]:
            self.set_entries([bad])
            with self.assertRaises(ValueError): self.build_docs()
        self.set_entries([self.entry,self.entry])
        with self.assertRaisesRegex(ValueError,'Duplicate API'): self.build_docs()

    def test_extension_namespace_and_package_requirement(self):
        self.set_entries([{**self.entry,'name':'hk.demo','callable':'hk.demo','package':'rqdatac_hk'}])
        self.build_docs({'rqdatac_hk':self.package})
        self.assertIn('需安装 `rqdatac_hk`',self.page('hk.demo'))
        self.assertIn('hk.demo(order_book_ids',self.page('hk.demo'))

    def test_hidden_parameters_keep_other_defaults_and_kwonly_arguments(self):
        node=ast.parse('def get_dividend(ids, adjusted=False, expect_df=True, market="cn", *, fields=None): pass').body[0]
        self.assertEqual(public_signature(node,'get_dividend'),"ids, market='cn', *, fields=None")

    def test_shared_market_docstring_link_resolves_from_generated_api(self):
        (self.refs/'market-data-fields.md').write_text('shared bar/tick fields')
        self.set_entries([{**self.entry,'name':'get_price','callable':'get_price'}])
        source=self.source.replace('以 order_book_id 为索引。','以 order_book_id 为索引。\n        字段参见独立文档《Bar/Tick 行情字段》（market-data-fields.md）。')
        (self.package/'api.py').write_text(source)
        self.build_docs()
        self.assertIn('(../../market-data-fields.md)',self.page('get_price'))
        self.assertNotIn('独立文档《',self.page('get_price'))

    def test_deprecated_alias_rejected_and_prose_points_to_current_namespace(self):
        source=self.source+'''\nexport_as_api(deprecated(func=demo, msg='demo_old will be deprecated in future. use consensus.demo instead.'), name='demo_old')\n'''
        source=source.replace('查询测试数据。','查询测试数据。参考 rqdatac.demo_old() 和 demo_old()。')
        (self.package/'api.py').write_text(source)
        self.build_docs()
        self.assertIn('参考 rqdatac.consensus.demo() 和 consensus.demo()。',self.page())
        before=self.snapshot()
        self.set_entries([{**self.entry,'name':'demo_old','callable':'demo_old'}])
        with self.assertRaisesRegex(ValueError,'Deprecated public alias'):
            self.build_docs()
        self.assertEqual(before,self.snapshot())

    def test_api_deprecation_is_distinct_from_parameter_and_field_deprecation(self):
        active=ast.parse(self.source.replace('查询日期。','查询日期。该参数已废弃。\n\n        .. deprecated:: 2').replace('数值。','数值（deprecated）。')).body[-1]
        self.assertFalse(api_is_deprecated(active))
        marked=ast.parse(self.source.replace('@decorator','@deprecated')).body[-1]
        self.assertTrue(api_is_deprecated(marked))
        legacy=ast.parse('def demo_old():\n    msg="demo_old is deprecated, please use futures.demo instead"\n    warnings.warn(msg)\n').body[0]
        self.assertEqual(deprecated_aliases(ast.Module(body=[legacy],type_ignores=[])),{'demo_old':'futures.demo'})

    def test_api_level_deprecation_preserves_existing_generated_files(self):
        self.build_docs()
        before=self.snapshot()
        (self.package/'api.py').write_text(self.source.replace('@decorator','@deprecated'))
        with self.assertRaisesRegex(ValueError,'Deprecated API'):
            self.build_docs()
        self.assertEqual(before,self.snapshot())


class RuntimeHelperTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def test_config_inspection_is_offline_and_never_exposes_secrets(self):
        output = io.StringIO()
        with patch.dict(os.environ, {'RQDATAC_CONF': 'rqdata://license:TEST-SECRET@host'}, clear=True), \
             patch('subprocess.run', side_effect=AssertionError('network forbidden')), \
             patch('importlib.util.find_spec', return_value=None), contextlib.redirect_stdout(output):
            self.assertEqual(inspect_env(), 0)
        result = json.loads(output.getvalue())
        self.assertEqual(result['configuration'], {'RQDATAC2_CONF': False, 'RQDATAC_CONF': True})
        self.assertNotIn('TEST-SECRET', output.getvalue())
        self.assertFalse(result['rqdatac_available'])

    def cli_response(self, records=None, returncode=0):
        records = records if records is not None else [
            {'order_book_id':'600519.XSHG','symbol':'贵州茅台','abbrev_symbol':'GZMT','status':'Active'},
            {'order_book_id':'600001.XSHG','symbol':'历史退市标的','status':'Delisted','de_listed_date':'2010-02-26'},
        ]
        return SimpleNamespace(returncode=returncode,
            stdout=''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in records),stderr='')

    def test_cli_generates_jsonl_without_sdk_or_date_filter(self):
        response=self.cli_response()
        with patch.dict(sys.modules, {'rqdatac':None}), \
             patch('init_asset_list.subprocess.run',return_value=response) as run:
            path=ensure_asset_list(cache_dir=self.root/'codes',cli='/custom path/rqdata')
        argv=run.call_args.args[0]
        self.assertEqual(argv[:3],['/custom path/rqdata','call','all_instruments'])
        self.assertEqual(json.loads(argv[argv.index('--payload')+1]),{'type':'CS','market':'cn'})
        self.assertEqual(argv[-2:],['--format','ndjson'])
        self.assertEqual(path.name,'cn_cs.jsonl')
        self.assertEqual(path.read_text(),response.stdout)
        rows=[json.loads(line) for line in path.read_text().splitlines()]
        self.assertEqual(rows[1]['status'],'Delisted')
        self.assertEqual(rows[1]['de_listed_date'],'2010-02-26')

    def test_fresh_cache_is_reused_without_cli_or_sdk(self):
        with patch('init_asset_list.subprocess.run',return_value=self.cli_response()):
            expected=ensure_asset_list(cache_dir=self.root/'codes')
        with patch.dict(sys.modules, {'rqdatac':None}), \
             patch('init_asset_list.subprocess.run',side_effect=AssertionError('network forbidden')):
            self.assertEqual(ensure_asset_list(cache_dir=self.root/'codes'),expected)

    def test_expiry_and_explicit_refresh_call_cli(self):
        with patch('init_asset_list.subprocess.run',return_value=self.cli_response()) as run:
            path=ensure_asset_list(cache_dir=self.root/'codes')
            os.utime(path,(0,0))
            ensure_asset_list(cache_dir=self.root/'codes')
            ensure_asset_list(cache_dir=self.root/'codes',refresh=True)
            self.assertEqual(run.call_count,3)

    def test_all_types_use_call_with_explicit_market_and_type(self):
        for market,kind in [('hk','CS'),('cn','ETF'),('cn','FUND'),('cn','Future'),('cn','Option'),('cn','INDX')]:
            with self.subTest(market=market,kind=kind), \
                 patch('init_asset_list.subprocess.run',return_value=self.cli_response()) as run:
                ensure_asset_list(market,kind,cache_dir=self.root/'codes')
                argv=run.call_args.args[0]
                self.assertEqual(argv[1:3],['call','all_instruments'])
                self.assertEqual(json.loads(argv[argv.index('--payload')+1]),{'type':kind,'market':market})

    def test_failure_preserves_old_list(self):
        with patch('init_asset_list.subprocess.run',return_value=self.cli_response()):
            path=ensure_asset_list(cache_dir=self.root/'codes')
        original=path.read_bytes()
        for error in [FileNotFoundError(),subprocess.TimeoutExpired('rqdata',90)]:
            with patch('init_asset_list.subprocess.run',side_effect=error), self.assertRaises(AssetListError):
                ensure_asset_list(cache_dir=self.root/'codes',refresh=True)
            self.assertEqual(path.read_bytes(),original)
        for response in [self.cli_response(returncode=1),self.cli_response([]),
                         SimpleNamespace(returncode=0,stdout='not JSON'),self.cli_response([{'symbol':'invalid'}]),
                         SimpleNamespace(returncode=0,stdout='[{"order_book_id":"123"}]')]:
            with patch('init_asset_list.subprocess.run',return_value=response), self.assertRaises(AssetListError):
                ensure_asset_list(cache_dir=self.root/'codes',refresh=True)
            self.assertEqual(path.read_bytes(),original)

    def test_failed_atomic_replace_preserves_old_list(self):
        with patch('init_asset_list.subprocess.run',return_value=self.cli_response()):
            path=ensure_asset_list(cache_dir=self.root/'codes')
        before=path.read_bytes()
        with patch('init_asset_list.subprocess.run',return_value=self.cli_response()), \
             patch.object(Path,'replace',side_effect=OSError('disk error')), self.assertRaises(OSError):
            ensure_asset_list(cache_dir=self.root/'codes',refresh=True)
        self.assertEqual(path.read_bytes(),before)
        self.assertEqual(list(path.parent.iterdir()),[path])

    def test_main_prints_only_path_and_hides_raw_cli_errors(self):
        with patch('init_asset_list.subprocess.run',return_value=self.cli_response()), \
             contextlib.redirect_stdout(io.StringIO()) as output:
            self.assertEqual(asset_main(['--cache-dir',str(self.root/'codes')]),0)
        path=Path(output.getvalue().strip())
        self.assertTrue(path.is_file())
        error=SimpleNamespace(returncode=1,stdout='TEST-SECRET',stderr='TEST-SECRET')
        with patch('init_asset_list.subprocess.run',return_value=error), \
             contextlib.redirect_stderr(io.StringIO()) as stderr, \
             contextlib.redirect_stdout(io.StringIO()) as stdout:
            self.assertEqual(asset_main(['--cache-dir',str(self.root/'codes'),'--refresh']),1)
        self.assertEqual(stdout.getvalue(),'')
        self.assertNotIn('TEST-SECRET',stderr.getvalue())

    def test_real_subprocess_and_rg_search_with_fake_cli(self):
        cli=self.root/'fake rqdata'
        cli.write_text('#!'+sys.executable+'\n'+
            'import json, os, sys\n'
            'args=sys.argv[1:]\n'
            'assert args[:2] == ["call", "all_instruments"]\n'
            'assert args[-2:] == ["--format", "ndjson"]\n'
            'assert "date" not in json.loads(args[args.index("--payload")+1])\n'
            'assert os.environ.get("RQDATAC2_CONF") == "test-config"\n'
            'print(json.dumps({"order_book_id":"600001.XSHG", "symbol":"退市标的", "abbrev_symbol":"DELISTED", "status":"Delisted"},ensure_ascii=False))\n')
        cli.chmod(0o755)
        with patch.dict(os.environ, {'RQDATAC2_CONF':'test-config'}):
            path=ensure_asset_list(cache_dir=self.root/'codes',cli=str(cli))
        cli.unlink()
        for flags,query in [(['-F'],'退市'),(['-i','-F'],'delisted'),(['-F'],'600001.XSHG')]:
            result=subprocess.run(['rg',*flags,'--',query,str(path)],capture_output=True,text=True)
            self.assertEqual(result.returncode,0)
            self.assertEqual(json.loads(result.stdout)['order_book_id'],'600001.XSHG')
        self.assertEqual(subprocess.run(['rg','-F','--','missing',str(path)],capture_output=True).returncode,1)
        with patch('init_asset_list.subprocess.run',side_effect=AssertionError('offline')):
            self.assertEqual(ensure_asset_list(cache_dir=self.root/'codes'),path)


class ShippedDocumentationTests(unittest.TestCase):
    def test_source_generated_content_matches_current_documentation_policy(self):
        refs=SKILL/'references'
        manifest=json.loads((refs/'api-manifest.json').read_text())
        self.assertEqual(manifest['source_kind'],'python_ast_docstrings')
        names={api['name'] for api in manifest['apis']}
        self.assertTrue({'convertible.rating','convertible.get_latest_rating'} <= names)
        self.assertNotIn('LiveMarketDataClient',names)
        self.assertIn('econ.get_factors',names)
        self.assertFalse({'fund.get_etf_components','fund.get_etf_cash_components',
                          'get_consensus_indicator','get_consensus_price','get_dominant_future',
                          'get_future_contracts','future_commission_margin','get_future_member_rank'} & names)
        for api in manifest['apis']:
            page=(refs/api['path']).read_text()
            with self.subTest(api=api['name']):
                self.assertNotIn('expect_df',page)
                self.assertNotIn('.head(2)',page)
                self.assertIn('## 示例',page)
                self.assertEqual(len(api['docstring_sha256']),64)
        private=(refs/'api/stock-mod/get_private_placement.md').read_text()
        self.assertIn('- rice_create_tm : pandas.Timestamp',private)
        self.assertIn('- listed_date : str',private)
        self.assertIn('futures.get_roll_yield(underlying_symbols,',(refs/'api/futures-mod/futures.get_roll_yield.md').read_text())
        self.assertIn('get_spot_benchmark_price(order_book_ids,',(refs/'api/spot-goods/get_spot_benchmark_price.md').read_text())

    def test_all_manifest_apis_are_present_and_indexed(self):
        refs = SKILL / 'references'
        manifest = json.loads((refs / 'api-manifest.json').read_text())
        index = (refs / 'api-index.md').read_text()
        self.assertGreater(manifest['api_count'], 200)
        for api in manifest['apis']:
            with self.subTest(api=api['path']):
                path = refs / api['path']
                self.assertTrue(path.is_file())
                self.assertIn(f']({api["path"]})', index)
                self.assertIn('```', path.read_text()) if api['name'] not in ('rqdatac.info', 'rqdatac.user.get_quota') else None
        self.assertEqual(len(list((refs / 'api').rglob('*.md'))), manifest['api_count'] + 15)

    def test_local_links_and_explicit_anchors_resolve(self):
        for doc in SKILL.rglob('*.md'):
            body = outside_fences(doc.read_text())
            targets = re.findall(r'\]\(([^\s)]+)', body)
            targets += re.findall(r'(?:href|src)=["\']([^"\']+)', body)
            for target in targets:
                if re.match(r'^[\w+.-]+:', target) or target.startswith('//'):
                    continue
                path_part, _, anchor = target.partition('#')
                path = (doc.parent / path_part).resolve() if path_part else doc
                with self.subTest(doc=str(doc.relative_to(SKILL)), target=target):
                    self.assertTrue(path.exists(), target)
                    if anchor and path.suffix == '.md':
                        content = path.read_text()
                        # Generated API cross-links use official explicit IDs.
                        if '/api/' in str(path):
                            self.assertTrue('{#' + anchor + '}' in content or f'id="{anchor}"' in content or f'name="{anchor}"' in content)

    def test_factor_catalog_counts_uniqueness_and_source_hashes(self):
        root = SKILL / 'references/factors'
        manifest = json.loads((root / 'manifest.json').read_text())
        for source in manifest['sources']:
            self.assertEqual(hashlib.sha256((root/source['file']).read_bytes()).hexdigest(),source['sha256'])
        for filename,key in [('macro-factors.jsonl','macro_count'),('financial-factors.jsonl','financial_count')]:
            records=[json.loads(line) for line in (root/filename).read_text().splitlines()]
            self.assertEqual(len(records),manifest[key])
            self.assertEqual(len({r['factor'] for r in records}),len(records))
            for record in records:
                self.assertTrue((root/'source'/record['source_file']).is_file())
                self.assertGreater(record['row'],1)
        financial=[json.loads(line) for line in (root/'financial-factors.jsonl').read_text().splitlines()]
        from collections import Counter
        self.assertEqual(dict(Counter(r['category'] for r in financial)),manifest['financial_categories'])

    def test_rg_factor_lookup_preserves_full_records(self):
        root=SKILL/'references/factors'
        for filename,keyword in [('macro-factors.jsonl','国内生产总值'),('financial-factors.jsonl','净资产收益率')]:
            result=subprocess.run(['rg','-F','--',keyword,str(root/filename)],capture_output=True,text=True)
            self.assertEqual(result.returncode,0)
            records=[json.loads(line) for line in result.stdout.splitlines()]
            self.assertTrue(all(r.get('factor') for r in records))

    def test_known_bad_boundaries_are_fixed(self):
        refs = SKILL / 'references/api'
        factor = (refs / 'stock-mod/get_factor.md').read_text()
        self.assertIn('financial-conventions.md', factor)
        previous = (refs / 'stock-mod/performance_forecast.md').read_text()
        self.assertNotIn('#### TTM 处理', previous)
        weights = (refs / 'ricequant-index/index_weights.md').read_text()
        self.assertNotIn('指数编制规则', weights)
        self.assertNotIn('rqdata-API-websocket}', (refs / 'generic-api/get_symbol_change_info.md').read_text())
        self.assertNotIn('## 米筐风险模型', (refs / 'risk-factors-mod/get_factor_exposure.md').read_text())


if __name__ == '__main__':
    unittest.main()
