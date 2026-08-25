# -*- coding: utf-8 -*-
"""验证 _gen_da_magic_zh.py 重建后的 TR 字典状态"""
import re

src = open('_gen_da_magic_zh.py', encoding='utf-8').read()
ns = {}
exec(src.split('if __name__')[0], ns)
TR = ns['TR']

print("TR 键数:", len(TR))

# 检查 9 个需含字面反斜杠n 的键
keys9 = [
    'THEY_ENTERED_MAGICAL_PROWESS_CHALLENGE_EFFECT',
    'THEY_ENTER_MAGICAL_PROWESS_CHALLENGE_EFFECT',
    'THEY_ENTERED_MAGICAL_PROWESS_DUEL_AGAINST_EFFECT',
    'THEY_ENTER_MAGICAL_PROWESS_DUEL_AGAINST_EFFECT',
    'default_hostile_spell_feud_desc',
    'rock_armor_modifier_desc',
    'DATAW_secret_events.0001.desc',
    'DATAW_secret_events.0101.worried.desc',
    'DATAW_secret_events.0101.positive_2.desc',
]
for k in keys9:
    v = TR.get(k, '<缺失>')
    if v == '<缺失>':
        print(f"{k}: [缺失]")
        continue
    bs_n = v.count('\\n')          # 字面反斜杠+n
    real_nl = v.count('\n')        # 真实换行
    print(f"{k}: 字面\\n x{bs_n} 真实换行 x{real_nl} | {v[:60]}")

# 找出值里含真实换行的键（不应存在）
bad = [k for k, v in TR.items() if '\n' in v]
print("\n含真实换行的键:", bad if bad else "无")

# 键数核对：缺失清单中非脚本键是否全覆盖
import json
miss = json.load(open('_pending/da_magic_missing.json', encoding='utf-8'))
script_only = {'spell_cooldown', 'spell_modifier_get', 'geet_moda', 'TRAIT_FLAG_DESC_magical_resistance_add'}
uncovered = [k for k in miss if k not in TR and k not in script_only]
print("\n缺失清单中未被 TR/SCRIPT_COPY 覆盖的键:", uncovered if uncovered else "无")
