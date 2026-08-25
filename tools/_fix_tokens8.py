# -*- coding: utf-8 -*-
"""修复 8 个令牌缺失键中的 7 个真实翻译问题（第 8 个 spell_name_caster_normal 属脚本内字符串汉化，改检查器豁免）

修复清单：
1. ciriane 3703.desc     : 地区 ID f_region_frostback_mountains -> world_ferelden_frostback_mountains
2. ciriane 4154.desc     : 补 [nahashin.GetHerHim]（himself 的 him）
3. dalish 2.desc         : 补 [sulevin_blade_owner.GetSheHe] + GetHerHis
4. major 0012.opt.a      : Glossary 显示文本内直引号 ' -> 弯引号 ’（U+2019，与 EN 一致）
5. sack 0005.desc        : 补 [ROOT.Char.GetHerHis]
6. startup 0007.d        : [eluvian|E] -> [Glossary('eluvian','Eluvian_GLOSS')]；修 #!A/#!The 残留英文
7. startup 0107.d        : 地区 ID o_region_gamord_mountains -> world_orlais_gamordan_peaks
"""
import os, sys

ZH_ROOT = r"D:/practice(练习)/web/Dragon-Age-Thedas-at-War---Chinese-Translate/Dragon-Age-Thedas-at-War---Chinese-Translate/localization/replace/simp_chinese/DATAW/DATAW_events"

FIXES = [
    # (文件名, 键, [(旧子串, 新子串), ...])
    ("DATAW_ciriane_rebellion_events_l_simp_chinese.yml", "dataw_ciriane_rebellion.3703.desc", [
        ("[GetGeographicalRegion('f_region_frostback_mountains').GetName]",
         "[GetGeographicalRegion('world_ferelden_frostback_mountains').GetName]"),
    ]),
    ("DATAW_ciriane_rebellion_events_l_simp_chinese.yml", "dataw_ciriane_rebellion.4154.desc", [
        ("[nahashin.GetFirstName]本人",
         "[nahashin.GetFirstName][nahashin.GetHerHim]本人"),
    ]),
    ("DATAW_dalish_blood_ritual_events_l_simp_chinese.yml", "DATAW_dalish_blood_ritual_events.2.desc", [
        ("显然，在这位可怜的逃生者逃离时，只听到贝拉拉带着病态的笑容，回应一名苦苦哀求的年轻士兵时说的一句话。",
         "显然，当[sulevin_blade_owner.GetSheHe]踏上[sulevin_blade_owner.GetHerHis]的逃亡之路时，这位可怜的逃生者只听到一句话——贝拉拉带着病态的笑容，回应一名苦苦哀求的年轻士兵。"),
    ]),
    ("DATAW_major_decisions_events_l_simp_chinese.yml", "DATAW_major_decision.0012.opt.a", [
        ("[Glossary('Andaran atish'an, Falon','andaran_atishan_falon_GLOSS')]",
         "[Glossary('Andaran atish\u2019an, Falon','andaran_atishan_falon_GLOSS')]"),
    ]),
    ("DATAW_sack_of_val_royeaux_events_l_simp_chinese.yml", "DATAW_sack_of_val_royeaux_events.0005.desc", [
        ("传播着关于瓦勒罗奥屠夫及其恶魔军团的故事。",
         "传播着关于瓦勒罗奥屠夫与[ROOT.Char.GetHerHis]恶魔军团的故事。"),
    ]),
    ("da_startup_events_l_simp_chinese.yml", "startup.0007.d", [
        ("当我穿过[eluvian|E]、在林中醒来时",
         "当我穿过[Glossary('eluvian','Eluvian_GLOSS')]、在林中醒来时"),
        ("#!A一棵树竟不仅开口", "#!一棵树竟不仅开口"),
        ("#!The那苍老", "#!那苍老"),
    ]),
    ("da_startup_events_l_simp_chinese.yml", "startup.0107.d", [
        ("[GetGeographicalRegion('o_region_gamord_mountains').GetName]",
         "[GetGeographicalRegion('world_orlais_gamordan_peaks').GetName]"),
    ]),
]

def main():
    ok = True
    for fname, key, subs in FIXES:
        p = os.path.join(ZH_ROOT, fname)
        raw = open(p, 'rb').read()
        had_bom = raw[:3] == b'\xef\xbb\xbf'
        text = (raw[3:] if had_bom else raw).decode('utf-8')
        lines = text.split('\r\n' if '\r\n' in text else '\n')
        crlf = '\r\n' in text
        found = False
        for i, ln in enumerate(lines):
            if ln.strip().startswith(key + ':'):
                found = True
                for old, new in subs:
                    if old not in ln:
                        print(f"FAIL: {fname}::{key} 未找到旧串: {old!r}")
                        ok = False
                        continue
                    ln = ln.replace(old, new)
                lines[i] = ln
        if not found:
            print(f"FAIL: {fname} 中找不到键 {key}")
            ok = False
            continue
        out = ('\r\n' if crlf else '\n').join(lines)
        data = (b'\xef\xbb\xbf' if had_bom else b'') + out.encode('utf-8')
        open(p, 'wb').write(data)
        print(f"OK: {fname}::{key} 已修复 ({len(subs)} 处)")
    print("ALL DONE" if ok else "有失败项")

if __name__ == '__main__':
    sys.exit(main())
