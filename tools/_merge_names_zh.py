#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
按 EN 顺序把缺失角色名合并进 ZH 文件（DATAW_character_names）
- 保留: BOM + CRLF + 文件头 + 已有译文原样
- 新增: 1332 个缺失键（来自 names_translated.json）
- 修复: EN 中存在但 ZH 已有机翻垃圾的 of_* 键（of_Ash 等）
- 尾巴: ZH 独有(EN 已删)的旧键按原值保留在文件末尾
"""
import json, os, re, sys

ROOT = r"D:/practice(练习)/web/Dragon-Age-Thedas-at-War---Chinese-Translate/Dragon-Age-Thedas-at-War---Chinese-Translate"
ZH = os.path.join(ROOT, "localization/replace/simp_chinese/names/DATAW_character_names_l_simp_chinese.yml")
EN = r"D:/steam/steamapps/workshop/content/1158310/3767974559/localization/replace/english/names/DATAW_character_names_l_english.yml"
TR = os.path.join(ROOT, "tools/_pending/names_translated.json")

sys.path.insert(0, os.path.join(ROOT, 'tools'))
from transliterate_names import transliterate

KEY_RE = re.compile(r'^(\s*)([A-Za-z][\w\x27’]*)(:\s*\d*)?(\s*)(")')


def extract_value(line, qpos):
    p = qpos + 1
    n = len(line)
    val = []
    while p < n:
        c = line[p]
        if c == '"':
            if p + 1 < n and line[p + 1] == '"':
                val.append('"'); p += 2; continue
            return ''.join(val), p + 1
        val.append(c); p += 1
    return ''.join(val), p


def parse(line):
    m = KEY_RE.match(line)
    if not m:
        return None
    qpos = m.end() - 1
    v, _ = extract_value(line, qpos)
    return m.group(2), v


def read_map(path):
    raw = open(path, 'rb').read()
    text = (raw[3:] if raw[:3] == b'\xef\xbb\xbf' else raw).decode('utf-8')
    d, order = {}, []
    for ln in text.split('\r\n' if '\r\n' in text else '\n'):
        p = parse(ln)
        if p and p[0] not in d:
            d[p[0]] = p[1]
            order.append(p[0])
    return d, order, text, raw[:3] == b'\xef\xbb\xbf'


def main():
    zh, zh_order, ztext, zbom = read_map(ZH)
    en, en_order, _, _ = read_map(EN)
    tr = json.load(open(TR, encoding='utf-8'))
    print(f"ZH={len(zh)} EN={len(en)} 缺失应译={len(tr)}")

    # 1) EN 键按序输出；缺失的补新译名；of_* 已有垃圾值顺手重译
    lines, add, fix = ['l_simp_chinese:'], 0, 0
    for k in en_order:
        if k in tr:
            lines.append(f' {k}: "{tr[k]}"')
            add += 1
        elif k in zh:
            v = zh[k]
            if k.startswith('of_') and re.match(r'^[奥姆克]', v):
                nv = transliterate(en[k])
                lines.append(f' {k}: "{nv}"')
                fix += 1
                print(f"  修复 of_: {k}: {v!r} -> {nv!r}")
            else:
                lines.append(f' {k}: "{v}"')
        else:
            print(f"  [警告] EN 键无译文无存量: {k}")
    # 2) ZH 独有旧键（EN 已删）保留在末尾
    stale = sorted(set(zh) - set(en))
    for k in stale:
        lines.append(f' {k}: "{zh[k]}"')
    print(f"新增={add} 修复={fix} 保留存量={len(en_order)-add-fix} 保留旧键={len(stale)}")

    # 3) 写回: BOM + CRLF + 末尾换行
    out = ('\r\n'.join(lines) + '\r\n').encode('utf-8')
    out = (b'\xef\xbb\xbf' if zbom else b'') + out
    open(ZH, 'wb').write(out)
    print(f"写入 {ZH}  (BOM={zbom}, CRLF, {len(lines)} 行)")


if __name__ == '__main__':
    main()
