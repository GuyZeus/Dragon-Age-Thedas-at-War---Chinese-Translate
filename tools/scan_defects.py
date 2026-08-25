#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
缺陷扫描：找出需要重译的条目。对每个中文 yml，配对同名英文 yml（simp_chinese <-> english）。
标记:
 - 含字面 "这 "（来自 "the " 直译）
 - 含 "阿恩斯" 等超长音译垃圾
 - 剔除 $vars$/[..] 后仍有 >=3 连续 ASCII 字母（遗留英文/未译）
 - zh 值 == en 值（整条未译，且 en 非空）
用法:
  python scan_defects.py --cat religion
  python scan_defects.py --cat culture
  python scan_defects.py --zh localization/replace/simp_chinese/religion/DATAW_religion_andrastianism_l_simp_chinese.yml
"""
import re, os, sys, argparse, json

ROOT = r"D:/practice(练习)/web/Dragon-Age-Thedas-at-War---Chinese-Translate/Dragon-Age-Thedas-at-War---Chinese-Translate"
ZH_ROOT = os.path.join(ROOT, "localization/replace/simp_chinese")
EN_ROOT = r"D:/steam/steamapps/workshop/content/1158310/3767974559/localization/replace/english"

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
            return ''.join(val), p
        val.append(c); p += 1
    return ''.join(val), p


def parse(line):
    m = KEY_RE.match(line)
    if not m:
        return None
    qpos = m.end() - 1
    v, _ = extract_value(line, qpos)
    return m.group(2), v


def strip_tokens(s):
    s = re.sub(r'\$[A-Za-z0-9_]+(\|[^$]*)?\$', '', s)  # $vars$ 及 $X|=+0$ 格式令牌
    s = re.sub(r'\[[^\]]*\]', '', s)        # 所有 [...] CK3 令牌（[code|E] / [ROOT.Faith.X] / [Concept(...)|E]）
    s = re.sub(r'#[A-Za-z][^#]*#!', '', s)  # #E $X$#! 等
    s = re.sub(r'@[A-Za-z_]+!', '', s)      # @garments_icon! / @dataw_icon! / @abbasid_icon! 等图标令牌
    return s


def is_pure_var(v):
    return bool(re.fullmatch(r'\s*\$[A-Za-z0-9_]+\$\s*', v or ''))


# CK3 localization 脚本函数名：含这些函数的整串是代码/脚本，不应要求翻译
SCRIPT_FN = r'\b(?:Select_|Select_int32|SelectLocalization|Subtract_int32|AddTextIf|GreaterThan_|LessThan_|Concatenate|Localize)\b'


def is_code_or_placeholder(v):
    """判断值是否属于「代码/脚本串 / 纯大写占位符 / 无字母格式串」，此类无需翻译。"""
    if not v:
        return True
    if re.search(SCRIPT_FN, v):
        return True
    v2 = re.sub(r'\\[nt]', '', v)              # 剥离字面 \n \t 转义（CK3 yml 以文本形式存储）
    s = strip_tokens(v2)
    if not re.search(r'[A-Za-z\u4e00-\u9fff]', s):
        return True                                   # 只剩空白/换行/符号（如 \n\n、–）
    if re.fullmatch(r"[\sA-Z0-9\-.'()_]+", s) and re.search(r'[A-Z]', s):
        return True                                   # 纯大写缩写/占位（DLC/TODO/TE/CHANTRY_CALENDAR）
    return False


def load(path):
    if not os.path.exists(path):
        return {}
    raw = open(path, 'rb').read()
    text = (raw[3:] if raw[:3] == b'\xef\xbb\xbf' else raw).decode('utf-8')
    d = {}
    for ln in text.split('\r\n' if '\r\n' in text else '\n'):
        p = parse(ln)
        if p and p[0] not in d:
            d[p[0]] = p[1]
    return d


def scan_file(zh_path):
    rel = os.path.relpath(zh_path, ZH_ROOT)
    en_path = os.path.join(EN_ROOT, rel).replace('_l_simp_chinese.yml', '_l_english.yml')
    zh = load(zh_path)
    en = load(en_path) if os.path.exists(en_path) else {}
    flags = []
    for k, v in zh.items():
        reasons = []
        if '这 ' in v:
            reasons.append('这-article')
        if '阿恩斯' in v or '阿恩斯' in v:
            reasons.append('long-translit')
        # 中文无冠词：*_article 键应为空；值为纯冠词词（这/那/的）的退化条目同样是机翻垃圾
        if k.endswith('_article') and v.strip():
            reasons.append('article-nonempty')
        if re.fullmatch(r'[这那的]\s*', v):
            reasons.append('article-word')
        # 词对词机翻垃圾：CJK 间残留空格（狼 朋友）或连字符（红-锤）
        if re.search(r'[一-鿿] [一-鿿]', v):
            reasons.append('cjk-space')
        if re.search(r'[一-鿿]-[一-鿿]', v):
            reasons.append('cjk-dash')
        if is_code_or_placeholder(v):
            continue   # 代码/脚本串、纯大写占位符、无字母格式串：不要求翻译
        s = strip_tokens(v)
        if re.search(r'[A-Za-z]{3,}', s) and not re.search(r'[一-鿿]', v):
            reasons.append('leftover-en')
        ev = en.get(k)
        if ev is not None and ev.strip() and v.strip() == ev.strip() \
                and not is_pure_var(ev) and not is_pure_var(v) \
                and strip_tokens(v).strip():
            reasons.append('untranslated')
        if reasons:
            flags.append((k, v, ev if ev is not None else '', reasons))
    return rel, flags


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cat', default=None)
    ap.add_argument('--zh', default=None)
    ap.add_argument('--json', action='store_true', help='输出 JSON')
    args = ap.parse_args()

    files = []
    if args.zh:
        files = [os.path.abspath(args.zh)]
    else:
        cat = args.cat or '.'
        base = os.path.join(ZH_ROOT, cat)
        for root, _, fs in os.walk(base):
            for f in fs:
                if f.endswith('_l_simp_chinese.yml'):
                    files.append(os.path.join(root, f))

    all_flags = {}
    total = 0
    for fp in sorted(files):
        rel, flags = scan_file(fp)
        if flags:
            all_flags[rel] = flags
            total += len(flags)
            print(f"\n### {rel}  ({len(flags)} defects)")
            for k, v, ev, reasons in flags:
                r = '/'.join(reasons)
                print(f"  [{r}] {k}")
                print(f"      ZH: {v[:70]}")
                if ev:
                    print(f"      EN: {ev[:70]}")

    print(f"\n=== TOTAL defects across {len(all_flags)} files: {total} ===")
    if args.json:
        with open(os.path.join(ROOT, 'tools', '_scan.json'), 'w', encoding='utf-8') as f:
            json.dump(all_flags, f, ensure_ascii=False, indent=2)


if __name__ == '__main__':
    main()
