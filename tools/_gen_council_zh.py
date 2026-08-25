#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""用官方中文 council_tasks 生成 DATaW ZH 文件：保留 EN 键序/注释/锁号，值替换为官方译法"""
import io, re

EN = r"D:/steam/steamapps/workshop/content/1158310/3767974559/localization/replace/english/council_tasks_l_english.yml"
ZH_SRC = r"D:/steam/steamapps/common/Crusader Kings III/game/localization/simp_chinese/council_tasks_l_simp_chinese.yml"
OUT = r"D:/practice(练习)/web/Dragon-Age-Thedas-at-War---Chinese-Translate/Dragon-Age-Thedas-at-War---Chinese-Translate/localization/replace/simp_chinese/council_tasks_l_simp_chinese.yml"

def read_kv(path):
    kv = {}
    with io.open(path, 'r', encoding='utf-8-sig', newline='') as f:
        for ln in f:
            ln = ln.strip()
            if not ln or ln.startswith('#'):
                continue
            m = re.match(r"^([A-Za-z][\w\x27\u2019.]*)\s*:\s*(\d+)?\s*(\"(.*)\"|'(.*)')$", ln)
            if m:
                kv[m.group(1)] = m.group(4) if m.group(4) is not None else m.group(5)
    return kv

zh = read_kv(ZH_SRC)
print("官方中文键数:", len(zh))

with io.open(EN, 'r', encoding='utf-8-sig', newline='') as f:
    en_lines = f.read()

nl = '\r\n' if '\r\n' in en_lines else '\n'
lines = en_lines.split(nl)
out_lines = []
prefix_re = re.compile(r'^(\s*)([A-Za-z][\w\x27\u2019.]*)(\s*:\s*\d*)(\s*)')
replaced = 0
unreplaced_keys = 0
kept = 0

for ln in lines:
    raw = ln
    m = prefix_re.match(raw)
    if m:
        after = raw[m.end():]
        if after[:1] in ('"', "'"):
            qchar = after[0]
            tail = raw.rstrip()
            if tail.endswith(qchar):
                key = m.group(2)
                lock = m.group(3) or ''
                indent = m.group(1)
                close_q = raw.rfind(qchar)
                value = raw[m.end() + 1:close_q]
                if key in zh:
                    value = zh[key]
                    replaced += 1
                else:
                    unreplaced_keys += 1
                out_lines.append(f'{indent}{key}{lock} "{value}"')
                continue
    out_lines.append(raw)
    kept += 1

new_keys = re.findall(r'^(\s*)([A-Za-z][\w\x27\u2019.]*)(\s*:\s*\d*)(\s*)(["\'])', '\n'.join(out_lines), re.M)
print("替换键数:", replaced, "| 官方中文无此键(保留EN值):", unreplaced_keys, "| 非键行原样保留:", kept)
print("输出键行数:", len(new_keys))

with io.open(OUT, 'w', encoding='utf-8-sig', newline='') as f:
    f.write(nl.join(out_lines))
print("已写出:", OUT)
