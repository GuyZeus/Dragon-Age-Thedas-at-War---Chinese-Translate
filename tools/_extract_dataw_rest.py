#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""批量提取 DATAW 类别剩余缺失键（除 da_magic 外）-> tools/_pending/dataw_rest_missing.json"""
import os, re, io, json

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
    en_files = {}
    for dp, _, fns in os.walk(EN_ROOT):
        for fn in fns:
            if fn.endswith('.yml') and not fn.startswith('~'):
                full = os.path.join(dp, fn)
                r = rel(full, EN_ROOT)
                if r.startswith('DATAW'):
                    en_files[r] = full

    out = {}
    for er, full in sorted(en_files.items()):
        if 'da_magic' in er:
            continue
        zr = er.replace('_l_english.yml', '_l_simp_chinese.yml')
        zp = os.path.join(ZH_ROOT, zr)
        if not os.path.exists(zp):
            print(f"[整文件未译] {er}")
            continue
        ek = read_keys(full)
        zk = read_keys(zp)
        miss = [k for k in ek if k not in zk]
        for k in miss:
            out[f"{er}||{k}"] = ek[k]

    print(f"除 da_magic 外缺失: {len(out)} 键")
    json.dump(out, open(os.path.join(ROOT, "tools/_pending/dataw_rest_missing.json"), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print("已写入 tools/_pending/dataw_rest_missing.json")


if __name__ == '__main__':
    main()
