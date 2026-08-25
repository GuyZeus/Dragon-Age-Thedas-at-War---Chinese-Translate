#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""提取 da_magic 缺失键 -> tools/_pending/da_magic_missing.json"""
import os, re, io, json

ROOT = r"D:/practice(练习)/web/Dragon-Age-Thedas-at-War---Chinese-Translate/Dragon-Age-Thedas-at-War---Chinese-Translate"
ZH = os.path.join(ROOT, "localization/replace/simp_chinese/DATAW/DATAW_events/da_magic_l_simp_chinese.yml")
EN = r"D:/steam/steamapps/workshop/content/1158310/3767974559/localization/replace/english/DATAW/DATAW_events/da_magic_l_english.yml"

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


en = read_keys(EN)
zh = read_keys(ZH)
miss = {k: en[k] for k in en if k not in zh}
print(f"EN={len(en)} ZH={len(zh)} 缺失={len(miss)}")

# 分类
pure_script = {k: v for k, v in miss.items() if v.startswith('[') or v == ''}
has_script = {k: v for k, v in miss.items() if '[' in v and k not in pure_script}
plain = {k: v for k, v in miss.items() if k not in pure_script and k not in has_script}
print(f"纯脚本(原样保留): {len(pure_script)}")
print(f"含脚本(需保令牌): {len(has_script)}")
print(f"纯文本: {len(plain)}")

os.makedirs(os.path.join(ROOT, "tools/_pending"), exist_ok=True)
json.dump(miss, open(os.path.join(ROOT, "tools/_pending/da_magic_missing.json"), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print("已写入 tools/_pending/da_magic_missing.json")
