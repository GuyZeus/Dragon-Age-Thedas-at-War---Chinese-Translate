#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""支持多行值的 KV 解析 + 列出 council_tasks 多行键及其官方中文对应"""
import io, re

def read_kv_multiline(path):
    """逐行解析，支持值跨多行（以行尾引号为闭合）。返回 {key: (lock, value)}，value 保留真换行"""
    kv = {}
    with io.open(path, 'r', encoding='utf-8-sig', newline='') as f:
        text = f.read()
    lines = re.split(r'\r\n|\n|\r', text)
    i = 0
    n = len(lines)
    while i < n:
        ln = lines[i]
        s = ln.strip()
        m = re.match(r"^([A-Za-z][\w\x27\u2019]*)\s*:\s*(\d+)?\s*([\"'])", s)
        if m:
            key, lock, q = m.group(1), m.group(2), m.group(3)
            rest = s[m.end():]  # 开引号后的内容
            # 检查闭引号是否在本行
            # 值 = rest 中到最后一个 q 之前
            # 注意值内可能有转义 qq
            if rest.endswith(q) and rest.count(q) > 0:
                # 本行闭合：值 = 去掉最后一个 q 前缀部分
                # 从右找最后一个 q（闭引号），但值内 "" 转义会使 rfind 找到闭引号
                close = rest.rfind(q)
                if close > 0 or rest.startswith(q) and close == 0:
                    value = rest[:close]
                else:
                    value = ''
                kv[key] = (lock, value)
                i += 1
                continue
            else:
                # 多行值：继续读直到行尾以 q 结尾
                parts = [rest]
                j = i + 1
                while j < n:
                    nxt = lines[j]
                    if nxt.rstrip().endswith(q):
                        parts.append(nxt.rstrip()[:-1])
                        break
                    else:
                        parts.append(nxt)
                        j += 1
                value = '\n'.join(parts)
                kv[key] = (lock, value)
                i = j + 1
                continue
        i += 1
    return kv

EN = r"D:/steam/steamapps/workshop/content/1158310/3767974559/localization/replace/english/council_tasks_l_english.yml"
ZH = r"D:/steam/steamapps/common/Crusader Kings III/game/localization/simp_chinese/council_tasks_l_simp_chinese.yml"

en = read_kv_multiline(EN)
zh = read_kv_multiline(ZH)
print("EN 键数(含多行):", len(en))
print("ZH 键数(含多行):", len(zh))

multi_en = {k: v for k, v in en.items() if '\n' in v[1]}
multi_zh = {k: v for k, v in zh.items() if '\n' in v[1]}
print("EN 多行值键:", len(multi_en))
print("ZH 多行值键:", len(multi_zh))

for k, (lock, v) in sorted(multi_en.items()):
    zv = zh.get(k, (None, '<ZH MISSING>'))[1]
    print()
    print("==", k, f"(lock {lock})")
    print("   EN:", repr(v[:200]))
    print("   ZH:", repr(zv[:200]))
