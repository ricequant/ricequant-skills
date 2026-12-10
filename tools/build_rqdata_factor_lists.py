#!/usr/bin/env python3
"""Maintainer-only conversion of downloaded official XLSX catalogs to static JSONL.

Requires openpyxl for read-only extraction. Never run during Skill invocation.
"""
import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'skills/basic/rqdata-python/references/factors'
SOURCES = {
    'macro-factors.xlsx': 'https://assets.ricequant.com/vendor/rqdata/econ_get_factors.xlsx',
    'financial-factors.xlsx': 'https://assets.ricequant.com/vendor/rqdata/衍生财务指标.xlsx',
    'income-statement.xlsx': 'https://assets.ricequant.com/vendor/rqdata/利润表.xlsx',
    'balance-sheet.xlsx': 'https://assets.ricequant.com/vendor/rqdata/资产负债表.xlsx',
    'cash-flow-statement.xlsx': 'https://assets.ricequant.com/vendor/rqdata/现金流量表.xlsx',
}
CATEGORIES = {'income-statement.xlsx': '利润表', 'balance-sheet.xlsx': '资产负债表',
              'cash-flow-statement.xlsx': '现金流量表'}


def convert(root=ROOT):
    import openpyxl
    macro, financial, sources = [], [], []
    for filename, url in SOURCES.items():
        path = root / 'source' / filename
        book = openpyxl.load_workbook(path, read_only=True, data_only=True)
        counts = {}
        try:
            for sheet in book:
                rows = list(sheet.iter_rows(values_only=True))
                count = 0
                for row_number, row in enumerate(rows[1:], 2):
                    if not row or row[0] is None or not str(row[0]).strip():
                        continue
                    factor = str(row[0]).strip()
                    provenance = {'source_file': filename, 'sheet': sheet.title, 'row': row_number}
                    if filename == 'macro-factors.xlsx':
                        if factor == '宏观因子名称':
                            continue
                        # Preserve original names verbatim apart from surrounding whitespace.
                        macro.append({'factor': factor, **provenance})
                    else:
                        if not re.fullmatch(r'[A-Za-z_][A-Za-z_0-9]*', factor):
                            raise ValueError(f'Unexpected field name in {filename}/{sheet.title}:{row_number}')
                        category = CATEGORIES.get(filename, sheet.title)
                        record = {'factor': factor, 'category': category}
                        if filename == 'financial-factors.xlsx':
                            record.update(name=row[1], description=row[2], formula=row[3])
                        else:
                            record.update(description=row[1])
                            if any(value is not None for value in row[2:]):
                                raise ValueError(f'Review extra source columns: {filename}:{row_number}')
                        financial.append({**record, **provenance})
                    count += 1
                counts[sheet.title] = count
        finally:
            book.close()
        sources.append({'file': 'source/' + filename, 'url': url,
                        'sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'sheet_counts': counts})
    for filename, records in [('macro-factors.jsonl', macro), ('financial-factors.jsonl', financial)]:
        if not records:
            raise ValueError(f'No records extracted for {filename}')
        (root / filename).write_text(''.join(json.dumps(row, ensure_ascii=False) + '\n' for row in records), encoding='utf-8')
    manifest = {'format': 1, 'builder': 'tools/build_rqdata_factor_lists.py',
                'macro_count': len(macro), 'macro_unique_names': len({r['factor'] for r in macro}),
                'financial_count': len(financial), 'financial_unique_names': len({r['factor'] for r in financial}),
                'financial_categories': dict(Counter(r['category'] for r in financial)), 'sources': sources}
    (root / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return manifest


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    result = convert(args.root)
    print(json.dumps({k:v for k,v in result.items() if k not in {'sources','builder','format'}}, ensure_ascii=False))
