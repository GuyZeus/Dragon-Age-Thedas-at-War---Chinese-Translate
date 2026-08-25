# -*- coding: utf-8 -*-
"""打印指定文件指定 key 的完整 ZH/EN 值"""
import sys

def load(path):
    raw = open(path, 'rb').read()
    text = (raw[3:] if raw[:3] == b'\xef\xbb\xbf' else raw).decode('utf-8')
    d = {}
    for ln in text.split('\r\n' if '\r\n' in text else '\n'):
        import re
        m = re.match(r'^(\s*)([A-Za-z][\w\x27’]*)(:\s*\d*)?(\s*)(")', ln)
        if not m:
            continue
        qpos = m.end() - 1
        p = qpos + 1
        n = len(ln)
        val = []
        while p < n:
            c = ln[p]
            if c == '"':
                if p + 1 < n and ln[p + 1] == '"':
                    val.append('"'); p += 2; continue
                break
            val.append(c); p += 1
        if m.group(2) not in d:
            d[m.group(2)] = ''.join(val)
    return d

zh = load(sys.argv[1])
en = load(sys.argv[2])
for k in sys.argv[3:]:
    print('=' * 100)
    print(f'[{k}]')
    print(f'  ZH: {zh.get(k, "!!MISSING")!r}')
    print(f'  EN: {en.get(k, "!!MISSING")!r}')
