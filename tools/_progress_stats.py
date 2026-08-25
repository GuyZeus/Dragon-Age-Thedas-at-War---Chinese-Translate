#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""统计 DA:TaW 汉化覆盖进度：EN 键总数 / ZH 已译键 / 缺失键 / 未配对文件"""
import os, re, io, json

EN_ROOT = r"D:/steam/steamapps/workshop/content/1158310/3767974559/localization/replace/english"
ZH_ROOT = r"D:/practice(练习)/web/Dragon-Age-Thedas-at-War---Chinese-Translate/Dragon-Age-Thedas-at-War---Chinese-Translate/localization/replace/simp_chinese"

KEY_RE = re.compile(r'^\s*([A-Za-z][\w\x27’]*)\s*:\s*(?:"(.*)"|(\'.*\'))\s*$')

def read_keys(path):
    """读取 yml 键->值，处理 BOM/CRLF，兼容 key:0 "val" 与 key: "val" 两种格式"""
    keys = {}
    with io.open(path, 'r', encoding='utf-8-sig', newline='') as f:
        for ln in f:
            ln = ln.strip()
            if not ln or ln.startswith('#') or not ln.endswith('"') and not ln.endswith("'"):
                continue
            # 处理 key:0 "value" / key: "value"
            m = re.match(r'^([A-Za-z][\w\x27’]*)\s*:\s*0?\s*(".*")$', ln)
            if not m:
                m = re.match(r'^([A-Za-z][\w\x27’]*)\s*:\s*(".*")$', ln)
            if not m:
                continue
            keys[m.group(1)] = m.group(2)
    return keys

def rel(p, root):
    return os.path.relpath(p, root).replace('\\', '/')

# 收集 EN 文件
en_files = {}
for dp, _, fns in os.walk(EN_ROOT):
    for fn in fns:
        if fn.endswith('.yml') and not fn.startswith('~'):
            full = os.path.join(dp, fn)
            r = rel(full, EN_ROOT)
            en_files[r] = full

zh_files = {}
for dp, _, fns in os.walk(ZH_ROOT):
    for fn in fns:
        if fn.endswith('.yml') and not fn.startswith('~'):
            full = os.path.join(dp, fn)
            r = rel(full, ZH_ROOT)
            zh_files[r] = full

# 文件名去语言后缀比对（en 文件 *_l_english.yml <-> *_l_simp_chinese.yml）
def to_paired(r):
    return r.replace('_l_english.yml', '_l_simp_chinese.yml')

paired = []
en_unpaired = []
for r, full in sorted(en_files.items()):
    zr = to_paired(r)
    if zr in zh_files:
        paired.append((r, zr))
    else:
        en_unpaired.append(r)

zh_extra = []
for r in sorted(zh_files):
    er = r.replace('_l_simp_chinese.yml', '_l_english.yml')
    if er not in en_files:
        zh_extra.append(r)

total_en_keys = 0
total_zh_keys = 0
missing = {}  # 按类别 -> [(file, key)]
per_file = []

for er, zr in paired:
    ek = read_keys(en_files[er])
    zk = read_keys(zh_files[zr])
    total_en_keys += len(ek)
    total_zh_keys += len(zk)
    miss = [k for k in ek if k not in zk]
    if miss:
        cat = er.split('/')[0]
        missing.setdefault(cat, []).extend([(er, k) for k in miss])
        per_file.append((er, len(miss), len(ek)))

# 未配对 EN 文件的键
unpaired_keys = 0
unpaired_by_cat = {}
for r in en_unpaired:
    k = read_keys(en_files[r])
    n = len(k)
    unpaired_keys += n
    cat = r.split('/')[0]
    unpaired_by_cat.setdefault(cat, []).append((r, n))

unpaired_keys = 0
unpaired_by_cat = {}
for r in en_unpaired:
    k = read_keys(en_files[r])
    n = len(k)
    unpaired_keys += n
    cat = r.split('/')[0]
    unpaired_by_cat.setdefault(cat, []).append((r, n))

if __name__ == '__main__':
    total_missing = sum(len(v) for v in missing.values())
    total_paired_en = total_en_keys
    total_paired_zh = total_en_keys - total_missing

    print("=" * 60)
    print(f"EN 文件总数: {len(en_files)}  (配对 {len(paired)} / 未配对 {len(en_unpaired)})")
    print(f"ZH 文件总数: {len(zh_files)}  (无 EN 对应的多余文件 {len(zh_extra)}: {zh_extra[:5]})")
    print(f"EN 键总数(全部): {total_en_keys + unpaired_keys}")
    print(f"  其中已配对 EN 键: {total_en_keys}")
    print(f"  其中未配对 EN 键(整个文件未译): {unpaired_keys}")
    print(f"配对文件 ZH 已译键: {total_paired_zh}")
    print(f"配对文件缺失键: {total_missing}")
    print(f"未配对缺失键: {unpaired_keys}")
    print(f"总缺失键: {total_missing + unpaired_keys}")
    total_all = total_en_keys + unpaired_keys
    done_all = total_paired_zh
    print("-" * 60)
    print(f"整体覆盖率: {done_all}/{total_all} = {done_all/total_all*100:.2f}%")
    print(f"配对文件覆盖率: {total_paired_zh}/{total_en_keys} = {total_paired_zh/total_en_keys*100:.2f}%")
    print("=" * 60)
    print("\n缺失键按类别(已配对文件):")
    for cat in sorted(missing, key=lambda c: -len(missing[c])):
        print(f"  {cat:28s} {len(missing[cat]):5d}")
    print("\n未配对 EN 文件(整个文件未译):")
    for cat in sorted(unpaired_by_cat, key=lambda cc: -sum(x[1] for x in unpaired_by_cat[cc])):
        tot = sum(x[1] for x in unpaired_by_cat[cat])
        files = [r for r, _ in unpaired_by_cat[cat]]
        print(f"  {cat:28s} {tot:5d} 键  {len(unpaired_by_cat[cat])} 文件: {files[:6]}")
