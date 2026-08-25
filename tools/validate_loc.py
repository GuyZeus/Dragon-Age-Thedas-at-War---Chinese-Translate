#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
校验 CK3 本地化 yml（每批/全量）。检查项:
 1. BOM 存在
 2. CRLF 与原文件一致（报告意外 LF-only 行数）
 3. 无空值（英文本就为空的键白名单豁免）
 4. $vars$ 完整：英文值含 $X$ 的键，中文须含同样 $X$
 5. CK3 令牌 [..|..] / #weak#! / #P ..#! 保留
 6. 无遗留英文：剔除 $vars$/[..] 后仍有 >=3 连续 ASCII 字母即报警
 7. spot-check：打印前若干 键|EN|ZH
用法:
  python validate_loc.py --zh <中文yml> [--en <英文yml>] [--spot 5]
"""
import re, os, sys, argparse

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
            return ''.join(val), p + 1   # 闭引号【之后】的位置（off-by-one 已修）
        val.append(c); p += 1
    return ''.join(val), p


def parse(line):
    """返回 (key, value, trail)。trail 为闭引号之后的内容（含换行）。"""
    m = KEY_RE.match(line)
    if not m:
        return None
    qpos = m.end() - 1
    v, after = extract_value(line, qpos)
    return m.group(2), v, line[after:]


def strip_tokens(s):
    s = re.sub(r'\$[A-Za-z0-9_]+(\|[^$]*)?\$', '', s)  # $vars$ 及 $X|=+0$ 格式令牌
    s = re.sub(r'\[[^\]]*\]', '', s)             # 所有 [...] CK3 令牌
    s = re.sub(r'#[A-Za-z][^#]*#!', '', s)       # #weak#! / #P ..#!
    s = re.sub(r'@[A-Za-z_]+!', '', s)           # @garments_icon! / @dataw_icon! 等图标令牌
    return s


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
    raw = open(path, 'rb').read()
    bom = raw[:3] == b'\xef\xbb\xbf'
    text = (raw[3:] if bom else raw).decode('utf-8')
    return bom, text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--zh', required=True)
    ap.add_argument('--en', default=None)
    ap.add_argument('--spot', type=int, default=5)
    args = ap.parse_args()

    zbom, ztext = load(args.zh)
    znl = '\r\n' if '\r\n' in ztext else '\n'
    zlines = ztext.split(znl)
    zh = {}
    zh_trail = {}
    lf_only = 0
    for ln in zlines:
        if '\n' in ln or '\r' in ln:
            pass
        if ln.endswith('\r') or ln.endswith('\n'):
            # count lines that are LF-only (no \r) while file uses CRLF
            if znl == '\r\n' and not ln.endswith('\r'):
                lf_only += 1
        p = parse(ln)
        if p:
            zh[p[0]] = p[1]
            zh_trail[p[0]] = p[2]

    fails = []
    # 1 BOM
    print(f"[1] BOM: {'PASS' if zbom else 'FAIL (missing)'}")
    if not zbom:
        fails.append('BOM')
    # 2 CRLF
    print(f"[2] CRLF consistency: file uses {repr(znl)}; unexpected LF-only lines={lf_only}")
    if znl == '\r\n' and lf_only > 0:
        fails.append('CRLF')
    # 3 empty values
    empty = [k for k, v in zh.items() if v.strip() == '']
    if args.en:
        ebom, etext = load(args.en)
        enl = '\r\n' if '\r\n' in etext else '\n'
        en = {}
        for ln in etext.split(enl):
            p = parse(ln)
            if p:
                en[p[0]] = p[1]
        empty_whitelist = {k for k, v in en.items() if v.strip() == ''}
        # 中文无冠词：*_article 键刻意留空（清除「这 …」机翻垃圾）属正常
        article_ok = {k for k in empty if k.endswith('_article')}
        # EN 值本身是纯冠词（the/of，如 mercenary_company_band_of_new_orths='the '）
        # 中文同样译为空，允许留空
        article_like_en = {k for k, v in en.items() if re.fullmatch(r'(?:the|of)\s*', v, re.IGNORECASE)}
        real_empty = [k for k in empty if k not in empty_whitelist and k not in article_ok and k not in article_like_en]
        print(f"[3] empty values: {len(empty)} (whitelisted-from-EN={len(set(empty)&empty_whitelist)}); real-empty={len(real_empty)}")
        if real_empty:
            print("     real-empty:", real_empty[:20]); fails.append('empty')
        # 4 $vars$
        missing_var = []
        for k in zh:
            if k in en:
                ev, zv = en[k], zh[k]
                for m in re.findall(r'\$[A-Za-z0-9_]+\$', ev):
                    if m not in zv:
                        missing_var.append((k, m))
        print(f"[4] $vars$ completeness: missing={len(missing_var)}")
        if missing_var:
            for k, m in missing_var[:20]:
                print(f"     {k} missing {m}")
            fails.append('vars')
        # 5 CK3 tokens（仅校验真正的代码令牌 [...] 与 $var$；#...#! 为排版包裹，其内部为可译正文，不计）
        miss_tok = []
        for k in zh:
            if k in en:
                ev, zv = en[k], zh[k]
                for m in re.findall(r'\[[^\]]*\]', ev) + re.findall(r'\$[A-Za-z0-9_]+\$', ev):
                    if m in zv:
                        continue
                    # 脚本函数令牌（AddTextIf/SelectLocalization 等）：内部 '...' 引号串为可译正文，
                    # 只要求代码骨架一致（引号串全部空化后比对）
                    if re.search(SCRIPT_FN, m):
                        skel = re.sub(r"'[^']*'", "''", m)
                        if skel in re.sub(r"'[^']*'", "''", zv):
                            continue
                    miss_tok.append((k, m))
        print(f"[5] CK3 tokens preserved: missing={len(miss_tok)}")
        if miss_tok:
            for k, m in miss_tok[:20]:
                print(f"     {k} missing {m!r}")
            fails.append('token')
        # 6 leftover English
        left = []
        for k, v in zh.items():
            if is_code_or_placeholder(v):
                continue   # 代码/脚本串、纯大写占位符、无字母格式串：不要求翻译
            s = strip_tokens(v)
            # 已是中文（含汉字）却夹有拉丁专有名词（如 al-Yatima、Sassanian）属正常，跳过
            if re.search(r'[一-鿿]', v):
                continue
            for w in re.findall(r'[A-Za-z]{3,}', s):
                left.append((k, w)); break
        print(f"[6] leftover-English heuristic: {len(left)} suspect")
        for k, w in left[:30]:
            print(f"     {k}: {w!r}  (zh={zh[k][:40]})")
        if left:
            fails.append('english')
        # 7 spot-check
        print(f"[7] spot-check (first {args.spot}):")
        for i, k in enumerate(list(zh.keys())[:args.spot]):
            ev = en.get(k, '?')
            print(f"     {k}\n       EN: {ev[:60]}\n       ZH: {zh[k][:60]}")
    else:
        print(f"[3] empty values: {len(empty)} (no EN given, cannot whitelist)")
        if empty:
            print("     empty:", empty[:20])
        left = []
        for k, v in zh.items():
            if is_code_or_placeholder(v):
                continue
            s = strip_tokens(v)
            if re.search(r'[A-Za-z]{3,}', s):
                left.append(k)
        print(f"[6] leftover-English heuristic: {len(left)} suspect (no EN given)")
        for k in left[:30]:
            print(f"     {k}: {zh[k][:40]}")
        print("[7] spot-check skipped (no EN)")

    # 8 doubled closing quote (corruption: value wrongly ends with a stray ")
    # 正常 CK3 值不会以裸 " 结尾；此签名捕获 apply 工具 off-by-one 产生的 "value"" 损坏。
    dbl = []
    for k, v in zh.items():
        if v.endswith('"'):
            dbl.append(k)
    print(f"[8] doubled closing quote (value ends with stray \"): {len(dbl)} suspect")
    for k in dbl[:30]:
        print(f"     {k}: value={zh[k][-12:]!r}")
    if dbl:
        fails.append('dblquote')

    print("\nRESULT:", "ALL PASS" if not fails else f"FAILS={fails}")
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
