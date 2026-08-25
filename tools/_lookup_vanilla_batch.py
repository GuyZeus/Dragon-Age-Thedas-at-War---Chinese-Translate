#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""批量查官方中文：输入缺失清单 -> 输出命中/未命中两组 JSON
用法: python _lookup_vanilla_batch.py [json路径] [输出前缀]
输出: {前缀}_found.json  {前缀}_missing.json
"""
import os, re, io, json, sys

ROOT = r"D:/practice(练习)/web/Dragon-Age-Thedas-at-War---Chinese-Translate/Dragon-Age-Thedas-at-War---Chinese-Translate"
VANILLA = r'D:/steam/steamapps/common/Crusader Kings III/game/localization/simp_chinese'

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


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "tools/_pending/category_missing.json")
    prefix = sys.argv[2] if len(sys.argv) > 2 else "vanilla_batch"
    d = json.load(open(src, encoding='utf-8'))
    need = set(k.split('||')[1] for k in d)

    # 官方中文目录全量扫描（限定相关子目录加速）
    scan_dirs = []
    for dp, _, _ in os.walk(VANILLA):
        scan_dirs.append(dp)
    vanilla = {}
    for dp in scan_dirs:
        for fn in os.listdir(dp):
            if not fn.endswith('.yml'):
                continue
            p = os.path.join(dp, fn)
            try:
                kk = read_keys(p)
            except Exception:
                continue
            for k, v in kk.items():
                if k in need:
                    vanilla[k] = (v, os.path.relpath(p, VANILLA))

    found = {}
    missing = {}
    for fullkey, enval in d.items():
        f, k = fullkey.split('||')
        if k in vanilla:
            found[fullkey] = {"en": enval, "zh": vanilla[k][0], "src": vanilla[k][1]}
        else:
            missing[fullkey] = enval

    fo = os.path.join(ROOT, f"tools/_pending/{prefix}_found.json")
    mo = os.path.join(ROOT, f"tools/_pending/{prefix}_missing.json")
    json.dump(found, open(fo, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(missing, open(mo, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f"命中官方中文: {len(found)} / 未命中: {len(missing)}")
    print(f"已写 {prefix}_found.json / {prefix}_missing.json")


if __name__ == '__main__':
    main()
