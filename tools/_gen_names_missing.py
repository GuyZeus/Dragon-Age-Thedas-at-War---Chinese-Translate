#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
补全 names 缺口: DATAW_character_names 缺失键的中文候选生成
- 优先: 官方 vanilla 中文 names 文件中的同英文值译名
- 兜底: 音译引擎 transliterate()
- 输出: tools/_pending/names_translated.json  + 难读清单统计
"""
import json, os, re, sys

ROOT = r"D:/practice(练习)/web/Dragon-Age-Thedas-at-War---Chinese-Translate/Dragon-Age-Thedas-at-War---Chinese-Translate"
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from transliterate_names import transliterate

VANILLA = r"D:/steam/steamapps/common/Crusader Kings III/game/localization/simp_chinese/names"
KEY_RE = re.compile(r'^\s*([A-Za-z][\w\x27’.]*)\s*:\s*\d*\s*(?:"(.*)"|\'(.*)\')\s*$')


def load_vanilla_map():
    m = {}
    for fn in os.listdir(VANILLA):
        if not fn.endswith('.yml'):
            continue
        for line in open(os.path.join(VANILLA, fn), encoding='utf-8-sig'):
            mm = KEY_RE.match(line)
            if mm:
                en = mm.group(1).strip()
                zh = (mm.group(2) or mm.group(3) or '').strip()
                if en and zh:
                    m[en] = zh
    return m


def main():
    miss = json.load(open(os.path.join(ROOT, 'tools/_pending/names_missing.json'), encoding='utf-8'))
    official = load_vanilla_map()
    print(f"missing={len(miss)}  vanilla_map={len(official)}")

    tr, used_official = {}, 0
    for k, v in sorted(miss.items()):
        if v in official:
            tr[k] = official[v]
            used_official += 1
        else:
            tr[k] = transliterate(v)
    json.dump(tr, open(os.path.join(ROOT, 'tools/_pending/names_translated.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print(f"translated={len(tr)}  official={used_official}  engine={len(tr)-used_official}")

    # ---- 难读清单 ----
    bad_er, bad_lead, bad_short, bad_of = [], [], [], []
    for k, v in sorted(tr.items()):
        if v.startswith('德·'):
            bad_of.append((k, v))
        elif len(v) <= 1:
            bad_short.append((k, v))
        elif v.startswith('尔'):
            bad_lead.append((k, v))
        elif '厄' in v or '尔尔' in v or '克厄' in v:
            bad_er.append((k, v))
    print(f"\n== 德·前缀 of_* {len(bad_of)} ==")
    for k, v in bad_of: print(f"  {k:20s} -> {v}")
    print(f"\n== 单字 {len(bad_short)} ==")
    for k, v in bad_short: print(f"  {k:20s} -> {v}")
    print(f"\n== 尔开头 {len(bad_lead)} ==")
    for k, v in bad_lead: print(f"  {k:20s} -> {v}")
    print(f"\n== 含厄/尔尔/克厄 {len(bad_er)} ==")
    for k, v in bad_er: print(f"  {k:20s} -> {v}")
    print(f"\n难读合计: {len(bad_of)+len(bad_short)+len(bad_lead)+len(bad_er)}")


if __name__ == '__main__':
    main()
