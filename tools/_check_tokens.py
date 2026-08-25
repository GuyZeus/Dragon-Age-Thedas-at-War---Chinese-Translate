# -*- coding: utf-8 -*-
"""令牌骨架比对 v2：只报 ZH 缺失 EN 令牌（集合差），忽略顺序差异"""
import os, re, io

ROOT = r"D:/practice(练习)/web/Dragon-Age-Thedas-at-War---Chinese-Translate/Dragon-Age-Thedas-at-War---Chinese-Translate"
ZH_ROOT = os.path.join(ROOT, "localization/replace/simp_chinese")
EN_ROOT = r"D:/steam/steamapps/workshop/content/1158310/3767974559/localization/replace/english"

KEY_RE = re.compile(r'^(\s*)([A-Za-z][\w\x27\u2019.]*)(:\s*\d*)?(\s*)(")')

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

def read_map(path):
    raw = open(path, 'rb').read()
    text = (raw[3:] if raw[:3] == b'\xef\xbb\xbf' else raw).decode('utf-8')
    d = {}
    for ln in text.split('\r\n' if '\r\n' in text else '\n'):
        m = KEY_RE.match(ln)
        if not m: continue
        v, _ = extract_value(ln, m.end() - 1)
        d[m.group(2)] = v
    return d

TOKENS = re.compile(r'\[[^\]]*\]|\$[^$\n]*\$|@[A-Za-z0-9_]+!|#indent_newline:\d+')

def tset(v):
    return set(TOKENS.findall(v))

def norm_tok(t):
    """归一化脚本令牌：纯 ASCII 标识符字符串（如 'spell_caster'、'Eluvian_GLOSS'）
    是脚本变量名/键名，保留逐字比较；其余（含空格、# 标记或非 ASCII 字符，如
    '#high You#! cast'、'施放'）是显示文本，汉化时允许翻译，替换为占位。"""
    def repl(mo):
        s = mo.group(1)
        if re.match(r'^[A-Za-z0-9_]+$', s):
            return "'" + s + "'"
        return "''"
    # AddTextIf(条件, '文本') 的字符串字面量是显示文本（如 Thedas 纪元名），
    # 汉化时允许翻译；条件内的 '(int32)NNN'/$VAR$ 本就不匹配纯标识符。
    if t.startswith('[AddTextIf('):
        return re.sub(r"'([^']*)'", lambda mo: "''", t)
    return re.sub(r"'([^']*)'", repl, t)

files = []
for dp, _, fns in os.walk(ZH_ROOT):
    for fn in fns:
        if fn.endswith('.yml') and not fn.startswith('~'):
            files.append(os.path.join(dp, fn))

real_missing = []
checked = 0
for zp in files:
    zr = os.path.relpath(zp, ZH_ROOT).replace('\\', '/')
    if not zr.startswith('DATAW'):
        continue
    er = zr.replace('_l_simp_chinese.yml', '_l_english.yml')
    ep = os.path.join(EN_ROOT, er)
    if not os.path.exists(ep):
        continue
    en, zh = read_map(ep), read_map(zp)
    for k in en:
        if k not in zh:
            continue
        ev, zv = en[k], zh[k]
        if ev == zv:
            continue
        et, zt = tset(ev), tset(zv)
        checked += 1
        missing = set()
        for m in (et - zt):
            # 豁免：ZH 中存在结构相同、仅引号内显示文本被汉化的令牌
            if any(norm_tok(m) == norm_tok(z) and m != z for z in zt):
                continue
            missing.add(m)
        if missing:
            real_missing.append((zr, k, sorted(missing)))

print(f"检查 {checked} 键")
if real_missing:
    print(f"ZH 缺失 EN 令牌: {len(real_missing)}")
    for zr, k, m in real_missing[:40]:
        print(f"  {zr}::{k}  缺: {m}")
else:
    print("无令牌缺失 ✓（顺序差异属正常语序调整）")
