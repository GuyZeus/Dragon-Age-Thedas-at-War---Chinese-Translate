#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
da_magic 缺失 170 键翻译合并脚本
- 按 EN 顺序输出: 已有键保留原值, 缺失键用本脚本翻译字典
- 保留: BOM + CRLF + 文件头
- 纯脚本键原样保留
"""
import os, re

ROOT = r"D:/practice(练习)/web/Dragon-Age-Thedas-at-War---Chinese-Translate/Dragon-Age-Thedas-at-War---Chinese-Translate"
ZH = os.path.join(ROOT, "localization/replace/simp_chinese/DATAW/DATAW_events/da_magic_l_simp_chinese.yml")
EN = r"D:/steam/steamapps/workshop/content/1158310/3767974559/localization/replace/english/DATAW/DATAW_events/da_magic_l_english.yml"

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


def parse(line):
    m = KEY_RE.match(line)
    if not m:
        return None
    qpos = m.end() - 1
    v, _ = extract_value(line, qpos)
    return m.group(2), v


def read_map(path):
    """CK3 重复键=后者覆盖（游戏实际生效最后定义），与游戏行为一致"""
    raw = open(path, 'rb').read()
    text = (raw[3:] if raw[:3] == b'\xef\xbb\xbf' else raw).decode('utf-8')
    d, order = {}, []
    for ln in text.split('\r\n' if '\r\n' in text else '\n'):
        p = parse(ln)
        if p:
            if p[0] not in d:
                order.append(p[0])
            d[p[0]] = p[1]  # 后者覆盖
    return d, order, text, raw[:3] == b'\xef\xbb\xbf'


# ============ 170 个缺失键的翻译 ============
# 纯脚本键 (值原样保留, 不在此列出)
TR = {
    # ---- Grey Warden / Calling ----
    "the_call_grows_louder_message_title": "歌声愈发响亮……",
    "trait_track_grey_warden": "召唤",
    "trait_track_grey_warden_desc": "召唤",
    "grey_warden_xp_gain_mult": "[GetTrait('grey_warden').GetName( GetNullCharacter )] [trait_level_track_xp|E] 获得",
    "trait_track_blood_desc": "人称\"玛列菲卡鲁姆\"的血[Concept('mage','Mages')|E]令人恐惧，不仅因其法术威力绝伦，更因其操控心智之能。[templar|E]们对血法师穷追不舍，然而任凭他们如何努力，柯克沃尔的血[dataw_magic|E]案例仍与年俱增。有人私下议论，正是骑士团的穷追猛打，逼得心怀善意的背教者走投无路，为求活命与自由而投身血魔法。",
    # ---- interactions ----
    "make_mage_interaction": "封为法师",
    "make_mage_interaction_desc": "将[recipient.GetShortUIName]封为法师",
    "remove_mage_interaction": "移除魔法能力",
    "remove_mage_interaction_desc": "移除[recipient.GetShortUIName]的魔法",
    "target_magic_interaction_player_desc": "以自身技艺担任施法者",
    "target_magic_interaction_court_enchanter_desc": "以你的宫廷附魔师担任施法者",
    # ---- spell cast results ----
    "spell_success_loc": "#P 成功#!",
    "spell_failure_loc": "#N 失败#!",
    "spell_success_desc_loc": "[spell_caster.GetFirstName]成功地对[spell_target.GetFirstName]施放了[Localize(Concatenate(spell_caster.MakeScope.Var('spell_selected').GetFlagName, '_perk_name' ))]",
    "spell_failure_desc_loc": "[spell_caster.GetFirstName]未能对[spell_target.GetFirstName]施放[Localize(Concatenate(spell_caster.MakeScope.Var('spell_selected').GetFlagName, '_perk_name' ))]",
    "spell_is_on_cooldown": "[Localize(Concatenate( GetPlayer.MakeScope.Var('spell_caster').Char.MakeScope.Var('spell_selected').GetFlagName, '_perk_name' ))]正在冷却",
    # ---- magical prowess challenge 系列 ----
    "I_ENTERED_MAGICAL_PROWESS_CHALLENGE_EFFECT": "发起 @magical_prowess!$game_concept_dataw_magical_prowess$ 挑战",
    "THEY_ENTERED_MAGICAL_PROWESS_CHALLENGE_EFFECT": "[CHARACTER.GetShortUIName|U]：\\n 发起 @magical_prowess!$game_concept_dataw_magical_prowess$ 挑战",
    "ENTERED_MAGICAL_PROWESS_CHALLENGE_EFFECT": "发起 @magical_prowess!$game_concept_dataw_magical_prowess$ 挑战",
    "I_ENTER_MAGICAL_PROWESS_CHALLENGE_EFFECT": "发起 @magical_prowess!$game_concept_dataw_magical_prowess$ 挑战",
    "THEY_ENTER_MAGICAL_PROWESS_CHALLENGE_EFFECT": "[CHARACTER.GetShortUIName|U]：\\n 发起 @magical_prowess!$game_concept_dataw_magical_prowess$ 挑战",
    "ENTERS_MAGICAL_PROWESS_CHALLENGE_EFFECT": "发起 @magical_prowess!$game_concept_dataw_magical_prowess$ 挑战",
    "I_ENTERED_MAGICAL_PROWESS_DUEL_AGAINST_EFFECT": "向[TARGET_CHARACTER.GetShortUIName]发起 @magical_prowess!$game_concept_dataw_magical_prowess$ 挑战",
    "THEY_ENTERED_MAGICAL_PROWESS_DUEL_AGAINST_EFFECT": "[CHARACTER.GetShortUIName|U]：\\n向[TARGET_CHARACTER.GetShortUIName]发起 @magical_prowess!$game_concept_dataw_magical_prowess$ 挑战",
    "ENTERED_MAGICAL_PROWESS_DUEL_AGAINST_EFFECT": "向[TARGET_CHARACTER.GetShortUIName]发起 @magical_prowess!$game_concept_dataw_magical_prowess$ 挑战",
    "I_ENTER_MAGICAL_PROWESS_DUEL_AGAINST_EFFECT": "向[TARGET_CHARACTER.GetShortUIName]发起 @magical_prowess!$game_concept_dataw_magical_prowess$ 挑战",
    "THEY_ENTER_MAGICAL_PROWESS_DUEL_AGAINST_EFFECT": "[CHARACTER.GetShortUIName|U]：\\n向[TARGET_CHARACTER.GetShortUIName]发起 @magical_prowess!$game_concept_dataw_magical_prowess$ 挑战",
    "ENTERS_MAGICAL_PROWESS_DUEL_AGAINST_EFFECT": "向[TARGET_CHARACTER.GetShortUIName]发起 @magical_prowess!$game_concept_dataw_magical_prowess$ 挑战",
    # ---- magical resistance 系列 ----
    "I_GAINED_MAGICAL_RESISTANCE_EFFECT": "你获得了 @magical_resistance!$VALUE|+0$",
    "I_LOST_MAGICAL_RESISTANCE_EFFECT": "你失去了 @magical_resistance!$VALUE|-0$",
    "THEY_GAINED_MAGICAL_RESISTANCE_EFFECT": "[CHARACTER.GetShortUIName|U]获得 @magical_resistance!$VALUE|+0$",
    "THEY_LOST_MAGICAL_RESISTANCE_EFFECT": "[CHARACTER.GetShortUIName|U]失去了 @magical_resistance!$VALUE|-0$",
    "GAINED_MAGICAL_RESISTANCE_EFFECT": "获得 @magical_resistance!$VALUE|+0$",
    "LOST_MAGICAL_RESISTANCE_EFFECT": "失去了 @magical_resistance!$VALUE|-0$",
    "I_GAIN_MAGICAL_RESISTANCE_EFFECT": "你获得 @magical_resistance!$VALUE|+0$",
    "I_LOSE_MAGICAL_RESISTANCE_EFFECT": "你失去 @magical_resistance!$VALUE|-0$",
    "THEY_GAIN_MAGICAL_RESISTANCE_EFFECT": "[CHARACTER.GetShortUIName|U]获得 @magical_resistance!$VALUE|+0$",
    "THEY_LOSE_MAGICAL_RESISTANCE_EFFECT": "[CHARACTER.GetShortUIName|U]失去 @magical_resistance!$VALUE|-0$",
    "GAIN_MAGICAL_RESISTANCE_EFFECT": "获得 @magical_resistance!$VALUE|+0$",
    "LOSE_MAGICAL_RESISTANCE_EFFECT": "失去 @magical_resistance!$VALUE|-0$",
    # ---- notifications ----
    "health.3101.mage": "我是[mage|E]，我可以自疗！",
    "hostile_spell_bad": "敌对法术",
    "hostile_spell_bad_with_text": "敌对法术",
    "default_hostile_spell_feud_desc": "#F 过往无法挽回，唯余灼烧的仇恨#!\\n",
    "spell_cast_notification": "你已对[GetPlayer.MakeScope.Var('spell_target').Char.GetFirstName]施放#P #EMP [Localize( Concatenate( GetPlayer.MakeScope.Var('spell_caster').Char.MakeScope.Var('spell_selected').GetFlagName, '_perk_name' ) )]#!#!",
    "inferno_target_title": "[spell_caster.GetFirstName]施放了敌对法术",
    "inferno_spell_caster_notification": "[spell_caster.GetFirstName]对[spell_caster.GetHerselfHimself]施放了[Localize(Concatenate(spell_caster.MakeScope.Var('spell_selected').GetFlagName, '_perk_name' ))]，你的军队元气大伤",
    "chain_lightning_spell_cast_notification_2": "你已对[enemy_knight.GetFirstName]施放#EMP 连锁闪电#!",
    "your_spell_target_is_dead": "你的法术目标已死亡",
    "you_need_to_be_a_mage": "你不是[mage|E]",
    "you_need_a_court_enchanter": "你需要一名[GetCourtPositionType( 'court_enchanter_court_position' ).GetName]",
    # ---- spell modifier (名称/描述/近期受过) ----
    "mass_heal_modifier": "群体治疗",
    "mass_heal_modifier_desc": "制作中",
    "had_mass_heal_modifier": "近期受过群体治疗",
    "had_mass_heal_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "rock_armor_modifier": "岩石铠甲",
    "rock_armor_modifier_desc": "一层岩石在此角色周身凝成甲壳，只要法术持续，便护其免受伤害。\\n#indent_newline:3 $BULLET$降低你死亡或被俘的风险，条件是你与对方皆身处[battles|E]战事#!#!",
    "had_rock_armor_modifier": "近期受过岩石铠甲",
    "had_rock_armor_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "inferno_modifier": "炽炎",
    "inferno_modifier_desc": "这名强悍法师正施放毁灭性法术，于战中向敌人倾泻火球风暴。",
    "had_inferno_modifier": "近期受过炽炎",
    "had_inferno_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "rejuvenate_modifier": "复苏",
    "rejuvenate_modifier_desc": "一名法师已施放此复苏之术，使其暂时获得更佳健康。",
    "had_rejuvenate_modifier": "近期受过复苏",
    "had_rejuvenate_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "had_life_ward_modifier": "已受生命守御",
    "had_life_ward_modifier_desc": "这名角色的生命曾因生命守御而延长，此术无法再对其施放。",
    "had_regeneration_modifier": "近期受过法师再生",
    "had_regeneration_modifier_desc": "这名角色的伤口或疾病曾被强效疗愈术医治，此术一段时间内无法再用于此人。",
    "had_stone_fist_modifier": "近期受过石拳",
    "had_stone_fist_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "heroic_offense_modifier": "英勇攻势",
    "heroic_offense_modifier_desc": "赋予目标强力的进攻增益。",
    "had_heroic_offense_modifier": "近期受过英勇攻势",
    "had_heroic_offense_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "haste_modifier": "疾速",
    "haste_modifier_desc": "这名角色及其随从的行军速度暂时提升。",
    "had_haste_modifier": "近期受过疾速",
    "had_haste_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "had_heal_modifier": "近期受过治疗",
    "had_heal_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "heroic_defense_modifier": "英勇守势",
    "heroic_defense_modifier_desc": "赋予目标强力的防御增益。",
    "had_heroic_defense_modifier": "近期受过英勇守势",
    "had_heroic_defense_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "winters_grasp_modifier": "冬之握",
    "winters_grasp_modifier_desc": "以冰封之握笼罩目标，减缓其行军速度、抗病力与武艺。",
    "had_winters_grasp_modifier": "近期受过冬之握",
    "had_winters_grasp_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "flame_blast_modifier": "烈焰冲击",
    "fiame_blast_modifier_desc": "向目标喷出一道火锥，削减其生命、武艺与抗病力。",
    "had_flame_blast_modifier": "近期受过烈焰冲击",
    "had_flame_blast_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "frost_weapons_modifier": "霜寒兵器",
    "frost_weapons_modifier_desc": "以寒冰包裹随从的兵器，提升其武艺与骑士战力。",
    "had_frost_weapons_modifier": "近期受过霜寒兵器",
    "had_frost_weapons_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "arcane_bolt_modifier": "奥术弹",
    "arcane_bolt_modifier_desc": "向目标射出一道未成形的奥术能量弹，使其受伤。",
    "had_arcane_bolt_modifier": "近期受过奥术弹",
    "had_arcane_bolt_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "had_dispel_magic_modifier": "近期受过法术驱散",
    "had_dispel_magic_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "mana_drain_modifier": "法力汲取",
    "mana_drain_modifier_desc": "从你的目标汲取法力。",
    "had_mana_drain_modifier": "近期受过法力汲取",
    "had_mana_drain_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "crushing_prison_modifier": "碾碎囚笼",
    "crushing_prison_modifier_desc": "将目标囚于不断收紧的魔法牢笼，大幅损害其生命、武艺与行军速度。",
    "had_crushing_prison_modifier": "近期受过碾碎囚笼",
    "had_crushing_prison_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "weakness_modifier": "虚弱",
    "weakness_modifier_desc": "削弱目标，降低其武艺与抗病力。",
    "had_weakness_modifier": "近期受过虚弱",
    "had_weakness_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "life_ward_modifier": "生命守御",
    "life_ward_modifier_desc": "对目标施放保护性守御，使其在 5 年内免于任何死因。此术每名目标仅可施放一次。",
    "chain_lightning_modifier": "连锁闪电",
    "chain_lightning_modifier_desc": "释放一道将跃向多个目标的闪电，大幅削弱其生命、武艺，以及骑士战力。",
    "had_chain_lightning_modifier": "近期受过连锁闪电",
    "had_chain_lightning_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "had_barrier_modifier": "近期受过屏障",
    "had_barrier_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "spell_wisp_modifier": "法术精魄",
    "spell_wisp_modifier_desc": "召唤一缕精魄以提升你的魔法造诣，代价是消耗法力。$dataw_spell_wisp_modifier_description_prowess_add$",
    "had_spell_wisp_modifier": "近期受过法术精魄",
    "had_spell_wisp_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "walking_bomb_modifier": "行尸炸弹",
    "walking_bomb_modifier_desc": "将一枚魔法炸弹注入你的目标，在短时期内削减其生命。若目标在炸弹生效期间死亡，它将爆炸，重创附近的目标。",
    "had_walking_bomb_modifier": "近期受过行尸炸弹",
    "had_walking_bomb_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "ancient_grudge_modifier": "远古怨怼",
    "ancient_grudge_modifier_desc": "双重不公的化身——一缕远古精魂与被弃的女子，追寻那被剥夺的复仇。",
    "mind_blast_modifier": "意志冲击",
    "mind_blast_modifier_desc": "投射一道念力能量波，使你的对手陷入眩晕。",
    "had_mind_blast_modifier": "近期受过意志冲击",
    "had_mind_blast_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "lightning_shock_modifier": "闪电冲击",
    "lightning_shock_modifier_desc": "向目标射出一道闪电，使其受伤并降低其武艺。",
    "had_lightning_shock_modifier": "近期受过闪电冲击",
    "had_lightning_shock_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    "had_mana_cleanse_modifier": "近期受过法力净化",
    "had_mana_cleanse_modifier_desc": "这名角色近期曾被施放此术，一段时间内无法再次受术。",
    # ---- perk / discovery ----
    "spell_undiscovered": "法术仍未被发现",
    "spell_discovered": "法术已被发现",
    "spell_target_doesnt_know": "[spell_target.GetFirstName]不知道是谁施放了它",
    "reinforce_soldiers_skill_failure": "缺乏灵感",
    "spell_discovered_on_target": "[spell_target.GetFirstName]发现你对[spell_target.GetHerHim]施放了敌对法术",
    "spell_target_has_died": "你的法术目标已死亡。你无法对死者施放法术。",
    "fallback_hostile_spell_castable_trigger_tt": "你未装备敌对法术。",
    "chain_lightning_target_title": "[spell_caster.GetFirstName]施放了敌对法术",
    "chain_lightning_spell_caster_notification": "[spell_caster.GetFirstName]对[enemy_knight.GetFirstName]施放了[Localize(Concatenate(spell_caster.MakeScope.Var('spell_selected').GetFlagName, '_perk_name' ))]，你的军队元气大伤",
    # ---- secret apostate events ----
    "DATAW_secret_events.0001.t": "我的秘密败露了！",
    "DATAW_secret_events.0001.desc": "[secret_exposer.Custom2('MyCharacterIntroduction', ROOT.Char)|U]将我的秘密公之于众！\\n\\n我的[dataw_magic|E]与施法之道如今人尽皆知，已成既定事实！",
    "DATAW_secret_events.0001.a": "身为[apostate|E]，我今后该如何自处？",
    "DATAW_secret_events.0101.negative.desc": "[secret_exposer.Custom2('MyCharacterIntroduction', ROOT.Char)|U]指控[owner.Custom2('MyCharacterIntroduction', ROOT.Char)]是[apostate|E]！其叙述的细节骇人听闻、卑劣至极！",
    "DATAW_secret_events.0101.positive_1.desc": "[secret_exposer.Custom2('MyCharacterIntroduction', ROOT.Char)|U]公开指控[owner.Custom2('MyCharacterIntroduction', ROOT.Char)]是[apostate|E]！",
    "DATAW_secret_events.0101.worried.desc": "\\n\\n我必须克制自己的[dataw_magic|E]，以免被其反噬。谁知道他们下一个会指认谁……",
    "DATAW_secret_events.0101.positive_2.desc": "\\n\\n我不明白这有什么可大惊小怪的。[dataw_magic|E]又不是什么反常的顽疾……",
    "DATAW_secret_events.0101.b": "[owner.GetFirstNameNoTooltip]必须为[owner.GetHerHis]罪行付出代价。卫兵！",
    "DATAW_secret_events.0106.likes_negative": "我万万……我万万没想到！",
    "DATAW_secret_events.0106.dislikes_negative": "违法！危险至极！",
    "DATAW_secret_events.0106.likes_positive": "这样的迫害是不对的！",
    "DATAW_secret_events.0106.dislikes_positive": "难道我们没有更重要的事要处理吗？",
}

# 纯脚本键: 值原样复制
SCRIPT_COPY = [
    "spell_cooldown", "spell_modifier_get", "geet_moda",
    "TRAIT_FLAG_DESC_magical_resistance_add",
]


def main():
    zh, zh_order, ztext, zbom = read_map(ZH)
    en, en_order, _, _ = read_map(EN)

    lines, add, script = ['l_simp_chinese:'], 0, 0
    for k in en_order:
        if k in TR:
            lines.append(f' {k}: "{TR[k]}"')
            add += 1
        elif k in SCRIPT_COPY:
            lines.append(f' {k}: "{en[k]}"')
            script += 1
        elif k in zh:
            lines.append(f' {k}: "{zh[k]}"')
        else:
            print(f"  [警告] 无译文无存量: {k}")
    # ZH 独有旧键
    stale = sorted(set(zh) - set(en))
    for k in stale:
        lines.append(f' {k}: "{zh[k]}"')

    print(f"新增翻译={add} 脚本原样={script} 保留存量={len(en_order)-add-script} 保留旧键={len(stale)}")

    out = ('\r\n'.join(lines) + '\r\n').encode('utf-8')
    out = (b'\xef\xbb\xbf' if zbom else b'') + out
    open(ZH, 'wb').write(out)
    print(f"写入 {ZH} (BOM={zbom}, CRLF, {len(lines)} 行)")


if __name__ == '__main__':
    main()
