#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""通用缺失键提取器：按类别（或全量）提取 EN 有而 ZH 无的键 -> tools/_pending/category_missing.json
用法: python _extract_category_missing.py [类别名|all]
类别名示例: dlc event_localization regions religion governments culture titles artifacts dynasties regiment memories lifestyles decisions
"""
import os, re, io, json, sys

ROOT = r"D:/practice(练习)/web/Dragon-Age-Thedas-at-War---Chinese-Translate/Dragon-Age-Thedas-at-War---Chinese-Translate"
ZH_ROOT = os.path.join(ROOT, "localization/replace/simp_chinese")
EN_ROOT = r"D:/steam/steamapps/workshop/content/1158310/3767974559/localization/replace/english"

KEY_RE = re.compile(r'^\s*([A-Za-z][\w\x27\u2019.]*)\s*:\s*\d*\s*(?:"(.*)"|\'(.*)\')\s*$')


def read_keys(path):
    keys = {}
    with io.open(path, 'r', encoding='utf-8-sig', newline='') as f:
        for ln in f:
            ln = ln.strip()
            if not ln or ln.startswith('#'):
                continue
            m = KEY_RE.match(ln)
            if not m:
                continue
            keys[m.group(1)] = m.group(2) if m.group(2) is not None else m.group(3)
    return keys


def rel(p, root):
    return os.path.relpath(p, root).replace('\\', '/')


def main():
    cat = sys.argv[1] if len(sys.argv) > 1 else 'all'
    en_files = {}
    for dp, _, fns in os.walk(EN_ROOT):
        for fn in fns:
            if fn.endswith('.yml') and not fn.startswith('~'):
                full = os.path.join(dp, fn)
                r = rel(full, EN_ROOT)
                en_files[r] = full

    out = {}
    no_zh = []
    for er, full in sorted(en_files.items()):
        if cat != 'all':
            top = er.split('/')[0]
            if top != cat:
                continue
        zr = er.replace('_l_english.yml', '_l_simp_chinese.yml')
        zp = os.path.join(ZH_ROOT, zr)
        if not os.path.exists(zp):
            ek = read_keys(full)
            no_zh.append((er, len(ek)))
            continue
        ek = read_keys(full)
        zk = read_keys(zp)
        miss = [k for k in ek if k not in zk]
        for k in miss:
            out[f"{er}||{k}"] = ek[k]

    print(f"类别 [{cat}] 缺失: {len(out)} 键")
    if no_zh:
        print(f"整文件未译: {len(no_zh)} 文件, {sum(n for _, n in no_zh)} 键")
        for er, n in no_zh:
            print(f"  {er}  ({n} 键)")
    json.dump(out, open(os.path.join(ROOT, "tools/_pending/category_missing.json"), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print("已写入 tools/_pending/category_missing.json")


if __name__ == '__main__':
    main()
