# -*- coding: utf-8 -*-
"""在 vanilla 官方中文目录下搜索指定 key，输出官方译名"""
import os
import re
import sys

VANILLA = r'D:/steam/steamapps/common/Crusader Kings III/game/localization/simp_chinese'

# 目标 key 列表（可传参数，缺省用内置）
DEFAULT_KEYS = [
    'body_of_water_a_lake', 'body_of_water_an_oasis', 'body_of_water_the_ocean',
    'body_of_water_a_river', 'random_example_name_default', 'venomous_creature_red_scorpion',
    'random_entertainment_text_beowulf', 'random_entertainment_text_niebelungenlied',
    'peasant_bread', 'curse_kreuzdonnerwetter', 'curse_by_the_blood', 'dog_type_lion_dog',
    'horned_mythical_creature_keewakw',
    'mythical_creature_britannia_fomorian', 'mythical_creature_britannia_fachan',
    'mythical_creature_west_europe_cockatrice', 'mythical_creature_west_europe_myrmecoleon',
    'mythical_creature_north_europe_tjelvar', 'mythical_creature_north_europe_fin',
    'mythical_creature_south_europe_basilisk', 'mythical_creature_south_europe_lhombri',
    'mythical_creature_east_europe_psoglav', 'mythical_creature_east_europe_sirin',
    'mythical_creature_west_africa_dodo', 'mythical_creature_west_africa_utelif',
    'mythical_creature_east_africa_liqimsa', 'mythical_creature_east_africa_bulgu',
    'mythical_creature_east_africa_opimachus', 'mythical_creature_middle_east_manticore',
    'mythical_creature_middle_east_behemoth', 'mythical_creature_middle_east_humbaba',
    'mythical_creature_india_makara', 'mythical_creature_india_yali',
    'mythical_creature_india_rakshasha', 'mythical_creature_east_asia_bashee',
    'mythical_creature_east_asia_camphruch', 'mythical_creature_other_cipactli',
]

keys = sys.argv[1:] if len(sys.argv) > 1 else DEFAULT_KEYS
need = set(keys)

# 收集所有 yml 中的 key->value
found = {}
for root, dirs, files in os.walk(VANILLA):
    for fn in files:
        if not fn.endswith('.yml'):
            continue
        p = os.path.join(root, fn)
        try:
            with open(p, encoding='utf-8-sig', errors='ignore') as f:
                content = f.read()
        except Exception:
            continue
        # vanilla 官方格式：缩进 + key: "value"（无数字 0）
        for m in re.finditer(r'^\s*([A-Za-z0-9_]+):\s*"((?:[^"]|"")*)"', content, re.M):
            k, v = m.group(1), m.group(2)
            if k in need:
                found[k] = (v, os.path.relpath(p, VANILLA))

missing = need - set(found)
for k in sorted(need):
    if k in found:
        v, src = found[k]
        print(f'[{k}] = {v!r}   <- {src}')
    else:
        print(f'[{k}] = *** NOT FOUND ***')
