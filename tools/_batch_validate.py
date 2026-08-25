#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""批量校验全部 ZH 文件（配对 EN），汇总 FAIL。复用 validate_loc 检查逻辑。"""
import io, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import validate_loc as V

ZH_ROOT = r"D:/practice(练习)/web/Dragon-Age-Thedas-at-War---Chinese-Translate/Dragon-Age-Thedas-at-War---Chinese-Translate/localization/replace/simp_chinese"
EN_ROOT = r"D:/steam/steamapps/workshop/content/1158310/3767974559/localization/replace/english"

def parse_kv(path):
    bom, text = V.load(path)
    nl = '\r\n' if '\r\n' in text else '\n'
    kv = {}
    lf_only = 0
    for ln in text.split(nl):
        if ln.endswith('\r') or ln.endswith('\n'):
            if nl == '\r\n' and not ln.endswith('\r'):
                lf_only += 1
        p = V.parse(ln)
        if p:
            kv[p[0]] = p[1]
    return bom, nl, lf_only, kv

results = []
for dp, _, fns in os.walk(ZH_ROOT):
    for fn in sorted(fns):
        if not fn.endswith('.yml'):
            continue
        zfull = os.path.join(dp, fn)
        rel = os.path.relpath(zfull, ZH_ROOT).replace('\\', '/')
        efull = os.path.join(EN_ROOT, rel.replace('_l_simp_chinese.yml', '_l_english.yml'))
        if not os.path.exists(efull):
            continue
        fails = []
        zbom, znl, zlf, zh = parse_kv(zfull)
        ebom, enl, elf, en = parse_kv(efull)
        # 1 BOM
        if not zbom: fails.append('BOM')
        # 2 CRLF
        if znl == '\r\n' and zlf > 0: fails.append('CRLF')
        # 3 empty
        empty = [k for k, v in zh.items() if v.strip() == '']
        ew = {k for k, v in en.items() if v.strip() == ''}
        article_ok = {k for k in empty if k.endswith('_article')}
        article_like_en = {k for k, v in en.items() if re.fullmatch(r'(?:the|of)\s*', v, re.IGNORECASE)}
        real_empty = [k for k in empty if k not in ew and k not in article_ok and k not in article_like_en]
        if real_empty: fails.append('empty')
        # 4 vars
        mv = []
        for k in zh:
            if k in en:
                for m in re.findall(r'\$[A-Za-z0-9_]+\$', en[k]):
                    if m not in zh[k]:
                        mv.append((k, m))
        if mv: fails.append('vars')
        # 5 tokens
        mt = []
        for k in zh:
            if k in en:
                ev, zv = en[k], zh[k]
                for m in re.findall(r'\[[^\]]*\]', ev) + re.findall(r'\$[A-Za-z0-9_]+\$', ev):
                    if m in zv:
                        continue
                    if re.search(V.SCRIPT_FN, m):
                        skel = re.sub(r"'[^']*'", "''", m)
                        if skel in re.sub(r"'[^']*'", "''", zv):
                            continue
                    mt.append((k, m))
        if mt: fails.append('token')
        # 6 leftover English
        le = []
        for k, v in zh.items():
            if V.is_code_or_placeholder(v):
                continue
            s = V.strip_tokens(v)
            if re.search(r'[一-鿿]', v):
                continue
            for w in re.findall(r'[A-Za-z]{3,}', s):
                le.append((k, w)); break
        if le: fails.append('english')
        # 8 dblquote
        dq = [k for k, v in zh.items() if v.endswith('"')]
        if dq: fails.append('dblquote')
        if fails:
            results.append((rel, fails))
        print(f"{'FAIL' if fails else 'PASS'} {rel} {fails}")

print()
print(f"===== 批量校验完成: {len(results)} FAIL / 全部配对文件 =====")
for rel, fails in results:
    print(f"  FAIL {rel}: {fails}")
