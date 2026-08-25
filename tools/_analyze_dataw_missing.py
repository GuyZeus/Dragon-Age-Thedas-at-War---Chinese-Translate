#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""分析 DATAW 类别配对文件缺失键分布 + 抽样内容（复用 _progress_stats 解析逻辑）"""
import os, re, io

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
    # 收集 EN DATAW 文件
    en_files = {}
    for dp, _, fns in os.walk(EN_ROOT):
        for fn in fns:
            if fn.endswith('.yml') and not fn.startswith('~'):
                full = os.path.join(dp, fn)
                r = rel(full, EN_ROOT)
                if r.startswith('DATAW'):
                    en_files[r] = full

    missing = {}
    for er, full in sorted(en_files.items()):
        zr = er.replace('_l_english.yml', '_l_simp_chinese.yml')
        zp = os.path.join(ZH_ROOT, zr)
        if not os.path.exists(zp):
            print(f"[整文件未译] {er}")
            continue
        ek = read_keys(full)
        zk = read_keys(zp)
        miss = [k for k in ek if k not in zk]
        if miss:
            missing[er] = (miss, ek)

    total = sum(len(v[0]) for v in missing.values())
    print(f"DATAW 类别配对文件缺失: {total} 键 / {len(missing)} 文件")
    print()
    for er, (miss, ek) in sorted(missing.items(), key=lambda x: -len(x[1][0])):
        print(f"--- {er}  缺失 {len(miss)}/{len(ek)}")
        for k in miss[:8]:
            print(f"    {k}: {ek[k][:90]}")
        if len(miss) > 8:
            print(f"    ... 等共 {len(miss)} 键")

    all_miss = {}
    for er, (miss, ek) in missing.items():
        for k in miss:
            all_miss[k] = ek[k]
    print()
    print("=== 缺失键值特征统计 ===")
    pure_script = sum(1 for v in all_miss.values() if v.startswith('[') or v == '0' or v == '')
    has_var = sum(1 for v in all_miss.values() if '$' in v)
    has_token = sum(1 for v in all_miss.values() if '[' in v or ']' in v)
    has_placeholder = sum(1 for v in all_miss.values() if '#' in v)
    print(f"总缺失: {len(all_miss)}")
    print(f"  空值/纯脚本: {pure_script}")
    print(f"  含$变量$: {has_var}")
    print(f"  含[令牌]: {has_token}")
    print(f"  含#占位符: {has_placeholder}")

    print()
    print("=== 抽样 10 条真实文本 ===")
    shown = 0
    for k, v in all_miss.items():
        if len(v) > 15 and not v.startswith('['):
            print(f"  {k}: {v[:160]}")
            shown += 1
            if shown >= 10:
                break


if __name__ == '__main__':
    main()
