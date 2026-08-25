#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按 EN 键序将缺失键插入 ZH 文件（增量补丁，保留 BOM/CRLF/锁号/缩进）
输入: JSON { "<en_rel_path>||<key>": zh_value }
"""
import os, re, io, json, sys

ROOT = r"D:/practice(练习)/web/Dragon-Age-Thedas-at-War---Chinese-Translate/Dragon-Age-Thedas-at-War---Chinese-Translate"
ZH_ROOT = os.path.join(ROOT, "localization/replace/simp_chinese")
EN_ROOT = r"D:/steam/steamapps/workshop/content/1158310/3767974559/localization/replace/english"

KEY_RE = re.compile(r'^(\s*)([A-Za-z][\w\x27\u2019.]*)(\s*:\s*\d*)(\s*)(["\'])')
VALUE_TAIL = {'"': '"', "'": "'"}


def parse_line(line):
    m = KEY_RE.match(line)
    if not m:
        return None
    indent, key, lock, spaces, qchar = m.groups()
    # 从开引号起解析值（支持 "" 转义字面引号 / '' 转义），返回 (value, 闭引号后位置)
    p = m.end()
    n = len(line)
    val = []
    while p < n:
        c = line[p]
        if c == qchar:
            if p + 1 < n and line[p + 1] == qchar:
                val.append(qchar); p += 2; continue
            return {'indent': indent, 'key': key, 'lock': lock, 'spaces': spaces,
                    'qchar': qchar, 'value': ''.join(val), 'tail': line[p + 1:]}
        val.append(c); p += 1
    return None


def read_lines(path):
    raw = open(path, 'rb').read()
    bom = raw[:3] == b'\xef\xbb\xbf'
    text = (raw[3:] if bom else raw).decode('utf-8')
    nl = '\r\n' if '\r\n' in text else '\n'
    return bom, nl, text.split(nl)


def build_new_line(en_line, zh_value):
    p = parse_line(en_line)
    q = p['qchar']
    safe = zh_value.replace(q, q + q)
    return f'{p["indent"]}{p["key"]}{p["lock"]}{p["spaces"]}{q}{safe}{q}{p["tail"]}'


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "tools/_pending/vanilla_batch_found.json")
    extra = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, "tools/_pending/vanilla_batch_missing.json")

    d = {}
    for sp in (src, extra):
        if not os.path.exists(sp):
            continue
        j = json.load(open(sp, encoding='utf-8'))
        for k, v in j.items():
            if isinstance(v, dict):
                d[k] = v.get('zh', v.get('en'))
            else:
                d[k] = v

    # 按文件分组
    groups = {}
    for fullkey, zhval in d.items():
        er, key = fullkey.split('||')
        groups.setdefault(er, []).append((key, zhval))

    total_ins = 0
    for er, items in sorted(groups.items()):
        zr = er.replace('_l_english.yml', '_l_simp_chinese.yml')
        zp = os.path.join(ZH_ROOT, zr)
        ep = os.path.join(EN_ROOT, er)
        if not os.path.exists(zp):
            print(f"[跳过] ZH 不存在: {zr}")
            continue
        bom, nl, zh_lines = read_lines(zp)
        _, _, en_lines = read_lines(ep)

        # EN 键序
        en_parsed = []
        zh_key_of_line = {}
        for i, ln in enumerate(zh_lines):
            p = parse_line(ln)
            if p:
                zh_key_of_line[p['key']] = i
        for ln in en_lines:
            p = parse_line(ln)
            if p:
                en_parsed.append((p['key'], ln))

        # 对每个缺失键：在 EN 序中找它之前的最近存在键（ZH 中有）
        item_map = dict(items)
        # 缺失键集合
        miss_keys = set(item_map)
        # 计算每个缺失键的插入点
        pending = []  # (anchor_key, key, new_line)
        last_existing = None  # 最近一个在 ZH 中存在的 EN 键
        for key, en_line in en_parsed:
            if key in miss_keys:
                if last_existing is not None:
                    pending.append((last_existing, key, build_new_line(en_line, item_map[key])))
                else:
                    pending.append((None, key, build_new_line(en_line, item_map[key])))
            elif key in zh_key_of_line:
                last_existing = key

        # 按锚点分组，同一锚点下保持 EN 序；从后往前插入
        # 先按锚点在 zh_lines 中的行号分组
        from collections import OrderedDict
        groups_by_anchor = OrderedDict()
        for anchor, key, nl_ in pending:
            groups_by_anchor.setdefault(anchor, []).append((key, nl_))
        insert_points = []  # (index, [lines])
        for anchor, lst in groups_by_anchor.items():
            if anchor is None:
                # 无锚点：插到文件头（语言行之后）
                idx = 0
                for i, ln in enumerate(zh_lines):
                    if ln.strip().startswith('l_simp_chinese'):
                        idx = i + 1
                        break
            else:
                idx = zh_key_of_line[anchor] + 1
            insert_points.append((idx, [l for _, l in lst]))

        # 从后往前插入
        for idx, new_lines in sorted(insert_points, key=lambda x: -x[0]):
            for j, l in enumerate(new_lines):
                zh_lines.insert(idx + j, l)

        out = nl.join(zh_lines)
        data = (b'\xef\xbb\xbf' if bom else b'') + out.encode('utf-8')
        open(zp, 'wb').write(data)
        total_ins += len(pending)
        print(f"[OK] {zr}: 插入 {len(pending)} 键")
        if not pending:
            print(f"    警告：无缺失键可插（可能键已存在或 EN 解析为空）")

    print(f"合计插入 {total_ins} 键")


if __name__ == '__main__':
    main()
