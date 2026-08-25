# -*- coding: utf-8 -*-
"""就地修复 DATAW_calendar_loc 中未翻译的 Thedas 纪元名。

背景：CK3 日期脚本（BOOKMARK_AGE_DATE / INGAME_AGE_DATE 等）把纪元名作为
单引号字面量直接输出显示，ZH 侧此前只有 CHANTRY_ANCIENT 译了「远古」，
其余 8 处键仍是英文（Ancient/Divine/.../Dragon）。

修复：全名纪元带「纪」后缀（远古纪/神圣纪/荣耀纪/高塔纪/黑暗纪/崇高纪/
钢铁纪/风暴纪/福佑纪/龙纪，与 CHANTRY_ANCIENT 的「远古」统一）；
缩写纪元（JOINED/LEFT_INNO_ERA_AGE_DATE）按 AddTextIf 位置序替换为
单字（远/神/荣/塔/黑/崇/钢/风/福/龙），顺带修复 EN 侧 Black 与 Blessed
同为 'B' 的撞车。

用法: python tools/_fix_calendar_era_zh.py
"""
import re
import sys

ZH = 'localization/replace/simp_chinese/DATAW/DATAW_calendar_loc_l_simp_chinese.yml'

# 全名纪元：单引号内字面量 -> 中文（含「纪」后缀）
FULL = {
    'Ancient': '远古纪',
    'Divine': '神圣纪',
    'Glory': '荣耀纪',
    'Towers': '高塔纪',
    'Black': '黑暗纪',
    'Exalted': '崇高纪',
    'Steel': '钢铁纪',
    'Storm': '风暴纪',
    'Blessed': '福佑纪',
    'Dragon': '龙纪',
}

# 缩写纪元：按 AddTextIf 出现顺序 1..10（Ancient..Dragon）
ABBR = ['远', '神', '荣', '塔', '黑', '崇', '钢', '风', '福', '龙']

FULL_KEYS = ['BOOKMARK_AGE_DATE', 'HOUSE_VIEW_AGE_DATE', 'RULER_DESIGNER_AGE_DATE',
             'CULTURE_AGE_DATE', 'BOOKMARK_AGE_DATE2', 'INGAME_AGE_DATE',
             'BOOKMARK_DATE', 'BOOKMARK_DATE2']
ABBR_KEYS = ['JOINED_INNO_ERA_AGE_DATE', 'LEFT_INNO_ERA_AGE_DATE']


def fix_full(val):
    for en, zh in FULL.items():
        val = val.replace("'" + en + "'", "'" + zh + "'")
    return val


def fix_abbr(val):
    state = {'i': 0}

    def rep(m):
        lit = m.group(1)
        if lit in ('A', 'D', 'G', 'T', 'B', 'E', 'Stl', 'Str'):
            i = state['i']
            state['i'] += 1
            if i < len(ABBR):
                return ", '" + ABBR[i] + "')"
        return m.group(0)

    return re.sub(r", '([A-Za-z]+)'\)", rep, val)


def main():
    raw = open(ZH, 'rb').read()
    has_bom = raw.startswith(b'\xef\xbb\xbf')
    text = raw.decode('utf-8-sig')
    eol = '\r\n' if '\r\n' in text else '\n'

    out = []
    changed = 0
    for line in text.splitlines():
        if not line.strip():
            out.append(line)
            continue
        key = line.split(':', 1)[0].strip()
        if key in FULL_KEYS:
            new = fix_full(line)
        elif key in ABBR_KEYS:
            new = fix_abbr(line)
        elif key == 'CHANTRY_ANCIENT':
            new = line.replace(' 远古', ' 远古纪')
        else:
            new = line
        changed += (new != line)
        out.append(new)

    data = eol.join(out) + eol
    if has_bom:
        data = '\ufeff' + data
    open(ZH, 'wb').write(data.encode('utf-8'))
    print('changed lines:', changed)

    # 自检：不应再有英文纪元名残留（单引号形式 + CHANTRY 裸词形式）
    joined = '\n'.join(out)
    leftover = re.findall(r"'(Ancient|Divine|Glory|Towers|Black|Exalted|Steel|Storm|Blessed|Dragon)'", joined)
    if ' Ancient' in joined or ' Ancient"' in joined:
        leftover.append('CHANTRY_ANCIENT裸词')
    print('leftover era literals:', leftover)
    if leftover:
        sys.exit(1)


if __name__ == '__main__':
    main()
