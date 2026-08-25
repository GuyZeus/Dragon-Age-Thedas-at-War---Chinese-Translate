# -*- coding: utf-8 -*-
"""恢复任务 #21 生成器引入的两类回归：
A. _gen_dataw_rest_zh.py 重写的所有 ZH 文件丢失 l_simp_chinese: 头行 -> 统一补齐
B. 5 个文件首键被截断（丢前 3 字节: 前导空格+键名前 2 字符）-> 恢复正确键名
"""
import os

ZH_ROOT = r"D:/practice(练习)/web/Dragon-Age-Thedas-at-War---Chinese-Translate/Dragon-Age-Thedas-at-War---Chinese-Translate/localization/replace/simp_chinese"

# 损坏首键 -> 正确键名（首行若以损坏前缀开头则替换，并补前导空格）
FIRST_KEY_FIX = {
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_simp_chinese.yml":
        ("taw_ciriane_rebellion.1000.t", "dataw_ciriane_rebellion.1000.t"),
    "DATAW/DATAW_events/DATAW_dalish_blood_ritual_events_l_simp_chinese.yml":
        ("TAW_dalish_blood_ritual_events.1.t", "DATAW_dalish_blood_ritual_events.1.t"),
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_simp_chinese.yml":
        ("TAW_major_decision.0001.tit", "DATAW_major_decision.0001.tit"),
    "DATAW/DATAW_events/DATAW_sack_of_val_royeaux_events_l_simp_chinese.yml":
        ("TAW_sack_of_val_royeaux_events.0002.tit", "DATAW_sack_of_val_royeaux_events.0002.tit"),
    "DATAW/DATAW_events/da_startup_events_l_simp_chinese.yml":
        ("ragraph_separator", "paragraph_separator"),
}

def main():
    fixed_first, fixed_header = [], []
    for dp, _, fns in os.walk(ZH_ROOT):
        for fn in sorted(fns):
            if not fn.endswith('.yml') or fn.startswith('~'):
                continue
            p = os.path.join(dp, fn)
            rel = os.path.relpath(p, ZH_ROOT).replace('\\', '/')
            raw = open(p, 'rb').read()
            bom = raw[:3] == b'\xef\xbb\xbf'
            text = (raw[3:] if bom else raw).decode('utf-8')
            crlf = '\r\n' in text
            lines = text.split('\r\n' if crlf else '\n')
            changed = False

            # B. 首键前缀修复
            if rel in FIRST_KEY_FIX:
                bad, good = FIRST_KEY_FIX[rel]
                if lines and lines[0].startswith(bad):
                    lines[0] = ' ' + good + lines[0][len(bad):]
                    changed = True
                    fixed_first.append(rel)

            # A. 头行补齐
            if lines and not lines[0].startswith('l_simp_chinese:'):
                lines.insert(0, 'l_simp_chinese:')
                changed = True
                fixed_header.append(rel)

            if not changed:
                continue
            out = ('\r\n' if crlf else '\n').join(lines) + ('\r\n' if crlf else '\n')
            data = (b'\xef\xbb\xbf' if bom else b'') + out.encode('utf-8')
            open(p, 'wb').write(data)

    print(f"首键修复: {len(fixed_first)}")
    for f in fixed_first:
        print("  ", f)
    print(f"头行补齐: {len(fixed_header)}")
    for f in fixed_header:
        print("  ", f)

if __name__ == '__main__':
    main()
