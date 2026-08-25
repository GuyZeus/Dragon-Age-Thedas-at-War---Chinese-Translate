# -*- coding: utf-8 -*-
"""从 _scan.json 提取指定文件的缺陷明细（key, ZH, EN, reasons）"""
import json
import sys

with open('tools/_scan.json', encoding='utf-8') as f:
    data = json.load(f)

targets = [t.replace('/', '\\') for t in sys.argv[1:]]
for t in targets:
    found = None
    for k in data:
        if k.replace('\\', '/').endswith(t.replace('\\', '/')):
            found = k
            break
    if found is None:
        print(f'!! NOT FOUND: {t}')
        continue
    print('=' * 100)
    print(f'FILE: {found} | count: {len(data[found])}')
    print('=' * 100)
    for key, zh, en, reasons in data[found]:
        print(f'[{key}]')
        print(f'  ZH: {zh!r}')
        print(f'  EN: {en!r}')
        print(f'  reasons: {reasons}')
