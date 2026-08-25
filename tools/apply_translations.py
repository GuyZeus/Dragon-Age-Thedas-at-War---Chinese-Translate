#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
将翻译映射应用到 CK3 本地化 yml（增量补丁，非整体重写）。
- 仅改写 map 中给出的键；其余行（注释/其它键/缩进/锁号/BOM/CRLF）原样保留。
- 支持重复键：同一 key 出现多次时，所有出现处都会被更新（取首个出现的缩进/锁号/尾随）。
- 支持从英文源插入「中文缺失、英文有」的键（追加到文件末，带英文锁号）。
- 值中的 " 自动转义为 ""（CK3 规则）。
用法:
  python apply_translations.py --zh <中文yml> --map <map.json> [--en <英文yml>] [--backup]
"""
import re, os, json, argparse, time

KEY_RE = re.compile(r'^(\s*)([A-Za-z][\w\x27’]*)(:\s*\d*)?(\s*)(")')


def extract_value(line, qpos):
    """从 qpos(开引号位置) 起解析 CK3 值（支持 "" 转义字面引号），返回 (value, 闭引号后位置)。"""
    p = qpos + 1
    n = len(line)
    val = []
    while p < n:
        c = line[p]
        if c == '"':
            if p + 1 < n and line[p + 1] == '"':
                val.append('"'); p += 2; continue
            return ''.join(val), p + 1   # 返回闭引号【之后】的位置（修复 off-by-one）
        val.append(c); p += 1
    return ''.join(val), p


def parse_key_line(line):
    m = KEY_RE.match(line)
    if not m:
        return None
    indent, key, lock, spaces, _ = m.groups()
    qpos = m.end() - 1
    value, after = extract_value(line, qpos)
    return {'indent': indent, 'key': key, 'lock': lock or '',
            'spaces': spaces, 'value': value, 'trail': line[after:]}


def apply_map(zh_path, map_dict, en_path=None, backup=False):
    raw = open(zh_path, 'rb').read()
    bom = raw[:3] == b'\xef\xbb\xbf'
    text = (raw[3:] if bom else raw).decode('utf-8')
    nl = '\r\n' if '\r\n' in text else ('\n' if '\n' in text else '\n')
    lines = text.split(nl)
    had_trailing = text.endswith('\n') or text.endswith('\r\n')

    key_to_idxs = {}
    parsed = []
    for i, line in enumerate(lines):
        p = parse_key_line(line)
        parsed.append(p)
        if p:
            key_to_idxs.setdefault(p['key'], []).append(i)

    applied, not_found = [], []
    for key, newval in map_dict.items():
        if key in key_to_idxs:
            for i in key_to_idxs[key]:
                p = parsed[i]
                safe = str(newval).replace('"', '""')
                lines[i] = f'{p["indent"]}{key}{p["lock"]}{p["spaces"]}"{safe}"{p["trail"]}'
            applied.append(key)
        else:
            not_found.append(key)

    inserted = []
    if not_found and en_path and os.path.exists(en_path):
        en_raw = open(en_path, 'rb').read()
        en_bom = en_raw[:3] == b'\xef\xbb\xbf'
        en_text = (en_raw[3:] if en_bom else en_raw).decode('utf-8')
        en_lines = en_text.split('\r\n' if '\r\n' in en_text else '\n')
        en_lock = {}
        for line in en_lines:
            m = re.match(r'^\s*([A-Za-z][\w\x27’]*)(:\s*\d*)?', line)
            if m and m.group(1) not in en_lock:
                en_lock[m.group(1)] = m.group(2) or ':0'
        for key in not_found:
            lock = en_lock.get(key, ':0')
            safe = str(map_dict[key]).replace('"', '""')
            lines.append(f'  {key}{lock} "{safe}"')
            inserted.append(key)
        not_found = [k for k in not_found if k not in inserted]

    out = nl.join(lines)
    if had_trailing:
        out += nl

    if backup:
        bdir = os.path.join(os.path.dirname(os.path.abspath(zh_path)), '_backups')
        os.makedirs(bdir, exist_ok=True)
        open(os.path.join(bdir, os.path.basename(zh_path) + '.' + str(int(time.time())) + '.bak'),
             'wb').write(raw)

    data = (b'\xef\xbb\xbf' if bom else b'') + out.encode('utf-8')
    open(zh_path, 'wb').write(data)
    return {'applied': applied, 'inserted': inserted, 'not_found': not_found}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--zh', required=True)
    ap.add_argument('--map', required=True)
    ap.add_argument('--en', default=None)
    ap.add_argument('--backup', action='store_true')
    args = ap.parse_args()
    with open(args.map, encoding='utf-8') as f:
        mp = json.load(f)
    r = apply_map(args.zh, mp, args.en, args.backup)
    print(f"applied={len(r['applied'])} inserted={len(r['inserted'])} not_found={len(r['not_found'])}")
    if r['not_found']:
        print("  NOT FOUND (not in zh nor en):", r['not_found'][:20])


if __name__ == '__main__':
    main()
