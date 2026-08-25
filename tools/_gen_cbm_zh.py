#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DATAW_child_birth_mage_events(194) + DATAW_interactions(6) 整文件翻译生成器
- 按 EN 键序输出, 200 键全翻
- 铁律: BOM(3字节) + 头行 l_simp_chinese: + CRLF
- 脚本占位符逐字保留, 术语与项目既有译名一致
"""
import os, re

ROOT = r"D:/practice(练习)/web/Dragon-Age-Thedas-at-War---Chinese-Translate/Dragon-Age-Thedas-at-War---Chinese-Translate"
ZH_CBM = os.path.join(ROOT, "localization/replace/simp_chinese/DATAW/DATAW_events/DATAW_child_birth_mage_events_l_simp_chinese.yml")
ZH_INT = os.path.join(ROOT, "localization/replace/simp_chinese/DATAW/DATAW_interactions_l_simp_chinese.yml")
EN_CBM = r"D:/steam/steamapps/workshop/content/1158310/3767974559/localization/replace/english/DATAW/DATAW_events/DATAW_child_birth_mage_events_l_english.yml"
EN_INT = r"D:/steam/steamapps/workshop/content/1158310/3767974559/localization/replace/english/DATAW/DATAW_interactions_l_english.yml"

KEY_RE = re.compile(r'^(\s*)([A-Za-z][\w\x27\u2019.]*)(\s*:\s*\d*)?(\s*)(")')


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
    raw = open(path, 'rb').read()
    text = (raw[3:] if raw[:3] == b'\xef\xbb\xbf' else raw).decode('utf-8')
    d, order = {}, []
    for ln in text.split('\r\n' if '\r\n' in text else '\n'):
        p = parse(ln)
        if p:
            if p[0] not in order:
                order.append(p[0])
            d[p[0]] = p[1]
    return d, order


# ============ 200 键翻译 ============
TR = {
    # ---- .0001 标题(6岁) ----
    "DATAW_child_birth_mage_events.0001.t_circle": "神秘事件频发于[GetPlayer.GetCapitalLocation.GetTitle.GetNameNoTier]",
    "DATAW_child_birth_mage_events.0001.t_unlanded_sages": "骚动不安的[GetPlayer.GetCapitalLocation.GetTitle.GetNameNoTier]",
    "DATAW_child_birth_mage_events.0001.t_mage_rule": "[GetPlayer.GetCapitalLocation.GetTitle.GetNameNoTier]的异常现象",
    "DATAW_child_birth_mage_events.0001.t_tranquil_solution": "骚动不安的[GetPlayer.GetCapitalLocation.GetTitle.GetNameNoTier]",
    "DATAW_child_birth_mage_events.0001.t_persecution": "[GetPlayer.GetCapitalLocation.GetTitle.GetNameNoTier]的诡异怪事",
    "DATAW_child_birth_mage_events.0001.t_forced_conscription": "[GetPlayer.GetCapitalLocation.GetTitle.GetNameNoTier]的莫名骚动",
    "DATAW_child_birth_mage_events.0001.t_unregulated_magic": "喧闹的[GetPlayer.GetCapitalLocation.GetTitle.GetNameNoTier]",
    # ---- .0001 描述 ----
    "DATAW_child_birth_mage_events.0001.desc_intro": "近来,[GetPlayer.GetCapitalLocation.GetTitle.GetNameNoTier]怪事频传——蜡烛骤然燃起绿焰,屋内炉火正旺水却结冰,物什凭空移动。\n\n",
    "DATAW_child_birth_mage_events.0001.desc_circle": "我已嘱托廷臣与仆从上报任何可疑之事,正当此时,我步入一间房间,竟见[child.GetFirstName]正施展着似乎是[dataw_magic|E]的法术,凭空召出烈焰。\n\n[ROOT.Char.GetFaith.HighGodName]在上!我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('child'))]是一名[mage|E]!\n\n我须立即将[child.GetFirstName]送往法师的[circle|E],让[child.GetSheHe]在那里学会如何安全运用[child.GetHerHis]魔法。",
    "DATAW_child_birth_mage_events.0001.desc_unlanded_sages": "我已嘱托廷臣与仆从留心异常,正当此时,我步入一间房间,竟见[child.GetFirstName]正施展着似乎是[dataw_magic|E]的法术,凭空召出烈焰。\n\n[ROOT.Char.GetFaith.HighGodName]在上!我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('child'))]是一名[mage|E]!\n\n此事该如何处置,我须早做决断。",
    "DATAW_child_birth_mage_events.0001.desc_mage_rule": "我已嘱托廷臣与仆从留意那些可疑之事,正当此时,我步入一间房间,竟见[child.GetFirstName]正施展着似乎是[dataw_magic|E]的法术,令物什凭空悬浮!\n\n[ROOT.Char.GetFaith.HighGodName]庇佑!我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('child'))]是一名[mage|E]!\n\n",
    "DATAW_child_birth_mage_events.0001.desc_mage_rule_rulermage": "我的血脉延续下去了,该如何培育[child.GetFirstName]的潜能,全系于我一身——我可将[child.GetFirstName]托付给[GetCourtPositionType('court_enchanter_court_position').GetName()]照料,也可亲自教导[child.GetFirstName]。",
    "DATAW_child_birth_mage_events.0001.desc_mage_rule_spousemage": "我配偶的血脉延续下去,而我的血脉才刚刚开始,该如何培育[child.GetFirstName]的潜能,全系于我一身——我应请我的配偶教导我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('child'))],或将[child.GetFirstName]托付给[GetCourtPositionType('court_enchanter_court_position').GetName()]照料。",
    "DATAW_child_birth_mage_events.0001.desc_mage_rule_both": "我们的血脉延续下去了,该如何培育[child.GetFirstName]的潜能,全系于我一身——我可以亲自教导我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('child'))],或请我的配偶教导[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('child'))],或将[child.GetFirstName]托付给[GetCourtPositionType('court_enchanter_court_position').GetName()]照料。",
    "DATAW_child_birth_mage_events.0001.desc_tranquil_solution": "我已嘱托廷臣与仆从上报任何可疑之事,正当此时,我步入一间房间,竟见[child.GetFirstName]正施展着似乎是[dataw_magic|E]的法术,凭空召出烈焰。[ROOT.Char.GetFaith.HighGodName]在上!我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('child'))]是一名[mage|E]——我必须召来执法者,施行[rite_of_tranquility|E],以防[child.GetHerHim]酿成祸患。",
    "DATAW_child_birth_mage_events.0001.desc_persecution": "我已嘱托廷臣与仆从上报任何可疑之事,正当此时,我步入一间房间,竟见[child.GetFirstName]正施展着似乎是[dataw_magic|E]的法术,凭空召出烈焰。[ROOT.Char.GetFaith.HighGodName]在上!我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('child'))]是一名[mage|E]——我必须告知神职人员——[mage|E]危险至极,必须予以囚禁或处决。",
    "DATAW_child_birth_mage_events.0001.desc_forced_conscription": "我已嘱托廷臣与仆从上报任何可疑之事,正当此时,我步入一间房间,竟见[child.GetFirstName]正施展着似乎是[dataw_magic|E]的法术,凭空召出烈焰。[ROOT.Char.GetFaith.HighGodName]在上!我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('child'))]是一名[mage|E]!\n\n",
    "DATAW_child_birth_mage_events.0001.desc_forced_conscription_is_top_liege": "我须以身作则,恪守我要求他人遵从的规矩——我的孩子将不得继承任何头衔,只能以仆役之身相待。",
    "DATAW_child_birth_mage_events.0001.desc_forced_conscription_not_top_liege": "我应禀报我的领主——[Concept('mage','Mages')|E]虽危险,却也大有用处,能胜任种种差事。",
    "DATAW_child_birth_mage_events.0001.desc_unregulated_magic": "我已嘱托廷臣与仆从上报任何可疑之事,正当此时,我步入一间房间,竟见[child.GetFirstName]正施展着似乎是[dataw_magic|E]的法术,凭空召出烈焰。\n\n[ROOT.Char.GetFaith.HighGodName]庇佑!我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('child'))]是一名[mage|E]!如今我必须为这孩子的前途做出抉择——",
    "DATAW_child_birth_mage_events.0001.desc_unregulated_magic_rulermage": "我可以亲自教导[child.GetFirstName]魔法之道,或请一位[GetCourtPositionType('court_enchanter_court_position').GetName()]代为施教。",
    "DATAW_child_birth_mage_events.0001.desc_unregulated_magic_spousemage": "我可以请[spouse.GetFirstName]教导[child.GetFirstName]魔法之道,或请一位[GetCourtPositionType('court_enchanter_court_position').GetName()]代为施教。",
    "DATAW_child_birth_mage_events.0001.desc_unregulated_magic_both": "我或[spouse.GetFirstName]皆可教导[child.GetFirstName]魔法之道,也可请一位[GetCourtPositionType('court_enchanter_court_position').GetName()]代为施教。",
    "DATAW_child_birth_mage_events.0001.desc_unregulated_magic_neither": "我应为[child.GetFirstName]指派一位[GetCourtPositionType('court_enchanter_court_position').GetName()],教导[child.GetHerHim]魔法之道。",
    # ---- .0001 选项 ----
    "DATAW_child_birth_mage_events.0001.opt_a_circle": "我必须召集圣殿骑士,护送[child.GetFirstName]安全前往议会。",
    "DATAW_child_birth_mage_events.0001.opt_a_tranquil_solution": "我必须召来执法者,唯有施行仪式才能保众人平安。",
    "DATAW_child_birth_mage_events.0001.opt_a_persecution": "我别无选择,家人的性命与领国的安宁高于一切。",
    "DATAW_child_birth_mage_events.0001.opt_a_forced_conscription": "我的孩子是一名[mage|E]。[child.GetSheHe|U]必须被征召。",
    "DATAW_child_birth_mage_events.0001.opt_b_circle": "[child.GetFirstName]尚年幼,不宜独自送往议会,且等上几年再说。",
    "DATAW_child_birth_mage_events.0001.opt_b_tranquil_solution": "[child.GetFirstName]尚年幼,经受不起仪式之苦!",
    "DATAW_child_birth_mage_events.0001.opt_b_circle_tt": "几年之后,你将再次审视[child.GetFirstNamePossessive]魔法天赋。",
    "DATAW_child_birth_mage_events.0001.opt_b_mage_accepted": "[child.GetFirstName]尚年幼,且让[child.GetHerHim]多保有几年纯真。",
    "DATAW_child_birth_mage_events.0001.opt_c_circle": "我不愿我的孩子落入圣殿骑士之手,沦为法师囚牢中的一员!",
    "DATAW_child_birth_mage_events.0001.opt_c_tranquil_solution": "我不愿我的孩子死于仪式!",
    "DATAW_child_birth_mage_events.0001.opt_c_persecution_not_callous": "[child.GetFirstName]尚年幼,不该被囚禁或处决!",
    "DATAW_child_birth_mage_events.0001.opt_c_persecution": "我不愿失去我的孩子!",
    "DATAW_child_birth_mage_events.0001.opt_d_circle_sadistic": "一名[mage|E]?我必须在它召来恶魔之前了结此事!",
    "DATAW_child_birth_mage_events.0001.opt_e_circle": "我或许可以亲自教导[child.GetFirstName],只是我们可能被教会发现。",
    "DATAW_child_birth_mage_events.0001.opt_e_mage_ruler": "是时候由我亲自教导[child.GetFirstName]魔法之道,以保[child.GetHerHis]平安。",
    "DATAW_child_birth_mage_events.0001.opt_e_mage_ruler_spouse": "[spouse.GetFirstName]将教导[child.GetFirstName]魔法之道,以保[child.GetHerHis]平安。",
    "EVENT_WINDOW_OPTION_COURT_ENCHANTER": "此选项因你的[GetCourtPositionType('court_enchanter_court_position').GetName()]的[aptitude|E]而可用",
    "DATAW_child_birth_mage_events.0001.opt_f_has_court_enchanter": "我将请[court_enchanter.GetFirstName]教导[child.GetFirstName]。",
    "DATAW_child_birth_mage_events.0001.opt_f_no_court_enchanter": "我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('child'))]需要一位导师!我将寻访一位[GetCourtPositionType('court_enchanter_court_position').GetName()]",
    "DATAW_child_birth_mage_events.0001.opt_g_ignore_melancholy": "那又如何?且让这孩子凭[child.GetHerHis]本事自行摸索吧。",
    # ---- .0002 标题(9岁) ----
    "DATAW_child_birth_mage_events.0002.t_circle": "幼年背教者",
    "DATAW_child_birth_mage_events.0002.t_unlanded_sages_or_unregulated_magic": "候任的法师",
    "DATAW_child_birth_mage_events.0002.t_mage_rule": "未来的法师",
    "DATAW_child_birth_mage_events.0002.t_tranquil_solution": "未来的隐患",
    "DATAW_child_birth_mage_events.0002.t_persecution": "渐长的危险",
    "DATAW_child_birth_mage_events.0002.t_forced_conscription": "危险的工具",
    # ---- .0002 描述 ----
    "DATAW_child_birth_mage_events.0002.desc_circle": "三年前,我第一次发现[child.GetFirstName]是一名[mage|E]。彼时我选择静观其变,让[child.GetHerHim]如寻常孩童一般成长。\n\n然而如今,我再度面对同样的抉择,而秘密暴露的风险与日俱增,关于诡异之事的报告也越来越多。\n\n总有一天,再难掩藏我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('child'))]的魔法之力..#bold 是时候为[child.GetFirstNamePossessive]的前途做出决断了吗?#!",
    "DATAW_child_birth_mage_events.0002.desc_unlanded_sages_or_unregulated_magic": "三年前,我第一次发现[child.GetFirstName]是一名[mage|E]。彼时我选择静观其变,让[child.GetFirstName]如寻常孩童一般成长。\n\n然而如今,我再度面对同样的抉择。魔法事关重大,若将一切寄望于运气、指望接受妥善训练后便不再生乱,实属危险。\n\n#bold 是时候做出决断了吗?#!\n\n",
    "DATAW_child_birth_mage_events.0002.desc_unlanded_sages_or_unregulated_magic_rulermage": "我可以亲自教导[child.GetFirstName],确保其通晓魔法,或请一位[GetCourtPositionType('court_enchanter_court_position').GetName()]代为施教。",
    "DATAW_child_birth_mage_events.0002.desc_unlanded_sages_or_unregulated_magic_spousemage": "我可以请[spouse.GetFirstName]教导[child.GetFirstName]魔法之道,或请一位[GetCourtPositionType('court_enchanter_court_position').GetName()]代为施教。",
    "DATAW_child_birth_mage_events.0002.desc_unlanded_sages_or_unregulated_magic_both": "我或[spouse.GetFirstName]皆可教导[child.GetFirstName]魔法之道,也可请一位[GetCourtPositionType('court_enchanter_court_position').GetName()]代为施教。",
    "DATAW_child_birth_mage_events.0002.desc_unlanded_sages_or_unregulated_magic_neither": "我应为[child.GetFirstName]指派一位[GetCourtPositionType('court_enchanter_court_position').GetName()],教导[child.GetHerHim]魔法之道。",
    "DATAW_child_birth_mage_events.0002.desc_mage_rule": "三年前,[child.GetFirstName]的魔法之力初现。我深知总有一天必须操心[child.GetHerHis]的魔法教育,但彼时我认为[child.GetSheHe]年纪尚幼,担不起[mage|E]的重责。\n\n然而如今,魔法失控的风险渐增,异象的报告也越来越多,我再度面临三年前的抉择\n\n#italic 对于[child.GetFirstName]的魔法之力,我究竟该如何是好?#!\n\n",
    "DATAW_child_birth_mage_events.0002.desc_mage_rule_both_or_either": "培育孩子们展露的任何魔法天赋是我的本分,我必须抉择以何种方式最好地做到这一点。",
    "DATAW_child_birth_mage_events.0002.desc_mage_rule_neither": "我们蒙恩育有一名身怀魔法之力的孩子,这是[ROOT.Char.GetHouse.GetBaseName]家族在[ROOT.Char.GetPrimaryTitle.GetBaseNameNoTier]留下印记的机缘。我必须寻一位法师来教导我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('child'))]。",
    "DATAW_child_birth_mage_events.0002.desc_tranquil_solution": "三年前,我第一次发现[child.GetFirstName]是一名[mage|E]。彼时我选择静观其变,让[child.GetFirstName]如寻常孩童一般成长。然而年复一年,魔法灾祸的几率与日俱增。\n\n[child.GetHerHim]沦为恶魔潜在通道的风险亦不可忽视。我是终于召来执法者施行安宁静仪,还是冒险让[child.GetFirstName]在[child.GetHerHis]家人身边多留些时日?",
    "DATAW_child_birth_mage_events.0002.desc_persecution": "三年前,我第一次发现[child.GetFirstName]是一名[mage|E]。彼时我选择静观其变,让[child.GetFirstName]如寻常孩童一般成长。然而年复一年,魔法灾祸的几率与日俱增。\n\n[child.GetHerHim]沦为恶魔潜在通道的风险亦不可忽视。是时候向神职人员告发我的孩子,让[child.GetHerHim]被处决或囚禁了吗?我也可以试着让[child.GetFirstName]与[child.GetHerHis]家人多团聚些时日,或将之偷偷送走。",
    "DATAW_child_birth_mage_events.0002.desc_forced_conscription": "三年前,我第一次发现[child.GetFirstName]是一名[mage|E]。彼时我选择静观其变,让[child.GetFirstName]如寻常孩童一般成长。然而年复一年,魔法灾祸的几率与日俱增。\n\n国法昭然:#bold [Concept('mage','Mages')|E]不是国民,而是供人驱使的工具。#!",
    "DATAW_child_birth_mage_events.0002.desc_forced_conscription_is_top_liege": "我将公开宣布我孩子的天赋,并正式褫夺[child.GetHerHim]的继承权。",
    "DATAW_child_birth_mage_events.0002.desc_forced_conscription_not_top_liege": "我再也拖延不得。我将禀报我的领主。",
    # ---- .0002 选项 ----
    "DATAW_child_birth_mage_events.0002.opt_a_circle": "是时候了。我必须将[child.GetFirstName]送往[circle|E]。",
    "DATAW_child_birth_mage_events.0002.opt_a_tranquil_solution": "我再也拖延不得。必须召来执法者。",
    "DATAW_child_birth_mage_events.0002.opt_a_persecution": "我别无选择,家人的性命与领国的安宁高于一切。",
    "DATAW_child_birth_mage_events.0002.opt_a_forced_conscription": "我的孩子是一名[mage|E]。[child.GetSheHe|U]必须被征召。",
    "DATAW_child_birth_mage_events.0002.opt_b_circle": "[child.GetFirstName]需要更多与[child.GetHerHis]家人相处的时光!九岁毕竟还太小。",
    "DATAW_child_birth_mage_events.0002.opt_b_forced_conscription": "我愿冒险,让[child.GetFirstName]与家人多相处些时日。",
    "DATAW_child_birth_mage_events.0002.opt_b_persecution": "我愿冒险,让[child.GetFirstName]多些时日再做决断。",
    "DATAW_child_birth_mage_events.0002.opt_b_tranquil_solution": "我愿冒险,让[child.GetFirstName]多留些时日再做决断。",
    "DATAW_child_birth_mage_events.0002.opt_b_circle_tt": "几年之后,你将再次审视[child.GetFirstNamePossessive]魔法天赋。",
    "DATAW_child_birth_mage_events.0002.opt_b_mage_accepted": "[child.GetFirstName]尚年幼,三年后再议此事。",
    "DATAW_child_birth_mage_events.0002.opt_c_circle": "我不愿我的孩子落入圣殿骑士之手,沦为法师囚牢中的一员!",
    "DATAW_child_birth_mage_events.0002.opt_c_persecution": "我不愿我的孩子被囚禁或处死——我必须将[child.GetHerHim]送走!",
    "DATAW_child_birth_mage_events.0002.opt_c_forced_conscription": "我不愿我的孩子被迫服役——我必须将[child.GetHerHim]送走!",
    "DATAW_child_birth_mage_events.0002.opt_c_tranquil_solution": "我的孩子不能沦为失去情感的[GetTrait('tranquil').GetName(ROOT.Char)]——我必须将[child.GetHerHim]送走。",
    "DATAW_child_birth_mage_events.0002.opt_d_persecution": "我再也拖延不得。必须告知神职人员。",
    "DATAW_child_birth_mage_events.0002.opt_d_circle_sadistic": "一名法师!我不能再任其逍遥,必须了结此事!",
    "DATAW_child_birth_mage_events.0002.opt_e_circle": "我或许可以亲自教导[child.GetFirstName],只是我们可能被教会发现。",
    "DATAW_child_birth_mage_events.0002.opt_e_mage_ruler": "是时候由我亲自教导[child.GetFirstName]魔法之道,以保[child.GetHerHis]平安。",
    "DATAW_child_birth_mage_events.0002.opt_e_mage_ruler_spouse": "我已给了[child.GetFirstName]足够的时间,[spouse.GetFirstName]将教导[child.GetFirstName]魔法之道,以保[child.GetHerHis]与我们的平安。",
    "DATAW_child_birth_mage_events.0002.opt_f_has_court_enchanter": "我将请[court_enchanter.GetFirstName]教导[child.GetFirstName]。",
    "DATAW_child_birth_mage_events.0002.opt_f_no_court_enchanter": "我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('child'))]需要一位导师!我将寻访一位[GetCourtPositionType('court_enchanter_court_position').GetName()]",
    "DATAW_child_birth_mage_events.0002.opt_g_circle": "[child.GetFirstName]理应享受青春。三年后再议此事。",
    "DATAW_child_birth_mage_events.0002.opt_g_mage_accepted": "那又如何?若[child.GetFirstName]想学魔法,[child.GetSheHe]就得[child.GetHerselfHimself]下功夫。",
    # ---- .0003 标题(12岁) ----
    "DATAW_child_birth_mage_events.0003.t_circle": "隐匿的背教者",
    "DATAW_child_birth_mage_events.0003.t_mage_rule": "[child.GetFirstName]的修行",
    "DATAW_child_birth_mage_events.0003.t_tranquil_solution": "失控的法师",
    "DATAW_child_birth_mage_events.0003.t_persecution": "未来的祸患",
    "DATAW_child_birth_mage_events.0003.t_forced_conscription": "未来的工具",
    "DATAW_child_birth_mage_events.0003.t_unlanded_sages_or_unregulated_magic": "[child.GetFirstName]的学业",
    # ---- .0003 描述 ----
    "DATAW_child_birth_mage_events.0003.desc_circle": "六年前,我第一次发现我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('child'))]是一名法师。我一次又一次地推迟就[child.GetHerHis]前途、[child.GetHerHis]魔法教育所做之决断,但我再也拖延不下去了。\n\n我仍可选择将[child.GetFirstName]送往[circle|E],让[ROOT.Char.GetFaith.GetName]的[ROOT.Char.GetFaith.DevoteeNeuter]如理应那般,在安全的环境中接受魔法教育。\n\n我可以选择置若罔闻,指望[child.GetFirstName]凭[child.GetHerHis]本事自行领悟魔法;也可以进一步触犯[ROOT.Char.GetFaith.GetName]的律法,寻一位背教法师来教导我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('child'))]。",
    "DATAW_child_birth_mage_events.0003.desc_circle_ruler_mage": "亲自教导孩子一途始终可行,只是教会时刻都在搜捕背教者的踪迹。",
    "DATAW_child_birth_mage_events.0003.desc_unlanded_sages_or_unregulated_magic": "六年多前,[child.GetFirstName]开始显露魔法之力。\n\n我选择等待,让[child.GetHerHim]免于研习魔法的重负而成长,但如今我必须就[child.GetFirstNamePossessive]的魔法教育做出最终决断。\n\n",
    "DATAW_child_birth_mage_events.0003.desc_unlanded_sages_or_unregulated_magic_rulermage": "若我想更多参与[child.GetHerHis]的未来,便可亲自教导我的孩子,也可以将[child.GetHerHim]托付给[GetCourtPositionType('court_enchanter_court_position').GetName()]照料。",
    "DATAW_child_birth_mage_events.0003.desc_unlanded_sages_or_unregulated_magic_spousemage": "我的[spouse.GetWifeHusband]可以教导我们的孩子,我也可以命一位[GetCourtPositionType('court_enchanter_court_position').GetName()]教导[child.GetHerHim]。",
    "DATAW_child_birth_mage_events.0003.desc_unlanded_sages_or_unregulated_magic_both": "我或[spouse.GetFirstName]皆可教导[child.GetFirstName]魔法之道,也可请一位[GetCourtPositionType('court_enchanter_court_position').GetName()]代为施教。",
    "DATAW_child_birth_mage_events.0003.desc_unlanded_sages_or_unregulated_magic_neither": "我可以为[child.GetFirstName]指派一位[GetCourtPositionType('court_enchanter_court_position').GetName()],教导[child.GetHerHim]魔法之道。",
    "DATAW_child_birth_mage_events.0003.desc_mage_rule": "六年前,[child.GetFirstName]被证实身怀魔法之力。我一再推迟[child.GetHerHis]的修行,但如今我必须做出决断。\n\n[child.GetFirstName]不久便将跻身[Concept('mage','Mages')|E]的权贵行列,[child.GetSheHe]必须做好准备,迎接善用自身力量的挑战。\n\n#bold #italic [child.GetFirstName]将踏上怎样的道路?#!#!",
    "DATAW_child_birth_mage_events.0003.desc_tranquil_solution": "六年前,我第一次发现我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('child'))]是一名法师。我一次又一次地推迟就[child.GetHerHis]前途所做之决断,但我再也拖延不下去了。\n\n我的时间所剩无几——我可以通知执法者施行安宁静仪;可以设法掩藏[child.GetHerHis]这可诅咒的能力,指望[child.GetFirstName]明智到不去动用、不被恶魔引诱;也可以进一步触犯[ROOT.Char.GetPrimaryTitle.GetBaseNameNoTier]的律法,设法偷偷送走我的孩子。\n\n",
    "DATAW_child_birth_mage_events.0003.desc_tranquil_solution_ruler_mage": "亲自教导孩子一途始终可行,只是风险颇大。",
    "DATAW_child_birth_mage_events.0003.desc_persecution": "六年前,我第一次发现我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('child'))]是一名法师。我一次又一次地推迟就[child.GetHerHis]前途所做之决断,但我再也拖延不下去了。\n\n我仍可选择向神职人员告发[child.GetFirstName],使其如[ROOT.Char.GetFaith.DevoteeNeuter]理应那般被处决或囚禁;可以选择无视[child.GetHerHis]这可诅咒的魔法,指望[child.GetFirstName]不会给我们家带来祸患;也可以进一步触犯[ROOT.Char.GetPrimaryTitle.GetBaseNameNoTier]的律法,设法偷偷送走我的孩子。\n\n",
    "DATAW_child_birth_mage_events.0003.desc_persecution_ruler_mage": "亲自教导孩子一途始终可行,只是风险颇大。",
    "DATAW_child_birth_mage_events.0003.desc_forced_conscription": "六年前,我第一次发现我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('child'))]是一名法师。我一次又一次地推迟就[child.GetHerHis]前途所做之决断,但我再也拖延不下去了。\n\n",
    "mothered": "诞下",
    "sired": "育有",
    "DATAW_child_birth_mage_events.0003.desc_forced_conscription_is_top_liege": "我可以公开宣布,我已[child.Custom('GetMotheredSired')]一名法师,并确保[child.GetSheHe]成年后即被征召;可以设法掩藏[child.GetHerHis]的能力,指望[child.GetFirstName]明智到不去动用;也可以进一步触犯[ROOT.Char.GetFaith.GetName]的律法,设法偷偷送走我的孩子。\n\n",
    "DATAW_child_birth_mage_events.0003.desc_forced_conscription_not_top_liege": "我仍可选择向我的领主告发[child.GetFirstName],让其如[ROOT.Char.GetFaith.DevoteeNeuter]理应那般被征召。\n\n",
    "DATAW_child_birth_mage_events.0003.desc_forced_conscription_ruler_mage": "#bold 亲自教导孩子一途始终可行,只是风险颇大。#!",
    # ---- .0003 选项 ----
    "DATAW_child_birth_mage_events.0003.opt_a_circle": "[child.GetFirstName]已到年龄,可送往议会安全修习魔法。",
    "DATAW_child_birth_mage_events.0003.opt_a_forced_conscription": "我的孩子是一名[mage|E]。[child.GetSheHe|U]必须被征召。",
    "DATAW_child_birth_mage_events.0003.opt_a_tranquil_solution": "是时候与我的孩子道别,召来执法者了。",
    "DATAW_child_birth_mage_events.0003.opt_a_persecution": "[child.GetFirstName]与[child.GetHerHis]家人相处的时间已经够久了,如今必须告知神职人员。",
    "DATAW_child_birth_mage_events.0003.opt_b_circle": "我无法忍受就此永远失去我的孩子,将他交给处处猜忌的圣殿骑士。",
    "DATAW_child_birth_mage_events.0003.opt_b_persecution": "我不忍失去我的孩子,我必须把[child.GetHerHim]送到安全之地!",
    "DATAW_child_birth_mage_events.0003.opt_b_circle_tt": "你将冒着被发现的风险,并进一步激怒教会。",
    "DATAW_child_birth_mage_events.0003.opt_b_mage_accepted": "[child.GetFirstName]尚年幼,三年后再议此事。",
    "DATAW_child_birth_mage_events.0003.opt_b_tranquil_solution": "我绝不容许我的孩子经受这野蛮的仪式,我要把[child.GetHerHim]送出去!",
    "DATAW_child_birth_mage_events.0003.opt_b_forced_conscription": "我的孩子不会沦为仆役,[child.GetSheHe]必须活在安全之地!",
    "DATAW_child_birth_mage_events.0003.opt_b_unlanded_sages_or_unregulated_magic": "[child.GetFirstName]需要修行,我将寻一位[GetCourtPositionType('court_enchanter_court_position').GetName()]来执教。",
    "DATAW_child_birth_mage_events.0003.opt_c_circle": "[child.GetFirstName]既不会进议会,也不会接受背教者的教导。",
    "DATAW_child_birth_mage_events.0003.opt_c_persecution": "我会无视[child.GetHerHis]的能力,但愿无人察觉。",
    "DATAW_child_birth_mage_events.0003.opt_c_tranquil_solution": "我会无视[child.GetHerHis]的能力,但愿无人察觉。",
    "DATAW_child_birth_mage_events.0003.opt_c_forced_conscription": "我会无视[child.GetHerHis]的能力,但愿无人察觉。",
    "DATAW_child_birth_mage_events.0003.opt_d_circle_sadistic": "我已经等够了!此等祸患必须趁恶魔现世前了结!",
    "DATAW_child_birth_mage_events.0003.opt_e_mage_ruler": "我将亲自教导[child.GetFirstName]魔法之道。",
    "DATAW_child_birth_mage_events.0003.opt_e_mage_ruler_spouse": "是时候由[spouse.GetFirstName]教导[child.GetFirstName]魔法之道了。",
    "DATAW_child_birth_mage_events.0003.opt_f_has_court_enchanter": "我再也拖延不得。[child.GetFirstName]必须交由我的[GetCourtPositionType('court_enchanter_court_position').GetName()]教导。",
    "DATAW_child_birth_mage_events.0003.opt_f_no_court_enchanter": "我将寻一位[GetCourtPositionType('court_enchanter_court_position').GetName()],好好地教导我的孩子魔法。",
    "DATAW_child_birth_mage_events.0003.opt_g_circle": "[child.GetFirstName]理应享受青春。三年后再议此事。",
    "DATAW_child_birth_mage_events.0003.opt_g_mage_accepted": "那又如何?若[child.GetFirstName]想学魔法,[child.GetSheHe]就得[child.GetHerselfHimself]下功夫。",
    # ---- .0004 孩子视角(12岁,被发现) ----
    "DATAW_child_birth_mage_events.0004.t": "发现魔法",
    "DATAW_child_birth_mage_events.0004.desc_intro": "我正坐在房间里,端详着别人给我的一本图画书,忽然听见一个和善的声音。我以为那是[ROOT.Char.Custom('GetCourtierPlural')]中的一员,便朝[ROOT.Char.Custom('GetDoor')]望去,期盼着看到什么人,却什么也没看见。我觉得古怪,环顾[ROOT.Char.Custom('GetRoom')],只见我的玩具箱在移动,可根本没有人碰它。\n\n我走向箱子,转眼间,自己竟到了一处全然不同的地方,一个世间法则似乎都不适用的地方。\n\n#bold 我恍然大悟…… #EMP 我正身处[fade|E]!#!#!\n\n",
    "DATAW_child_birth_mage_events.0004.desc_circle": "这意味着我是一名[mage|E]……我必须藏好自己的力量,因为[ROOT.Char.GetFaith.HighGodName]并不善待我这类人。",
    "DATAW_child_birth_mage_events.0004.desc_mage_rule": "[ROOT.Char.GetFaith.HighGodName]在上!我是一名[mage|E]!我的命运已然注定!",
    "DATAW_child_birth_mage_events.0004.desc_tranquil_solution": "这意味着我是一名[mage|E]……我必须藏好自己的力量,因为[ROOT.Char.GetFaith.HighGodName]并不善待我这类人。",
    "DATAW_child_birth_mage_events.0004.desc_persecution": "这意味着我是一名[mage|E]……我必须藏好自己的力量,因为[ROOT.Char.GetFaith.HighGodName]并不善待我这类人。",
    "DATAW_child_birth_mage_events.0004.desc_forced_conscription": "这意味着我是一名[mage|E]……我必须藏好自己的力量,因为[ROOT.Char.GetFaith.HighGodName]并不善待我这类人。",
    "DATAW_child_birth_mage_events.0004.desc_unlanded_sages": "这意味着我是一名[mage|E]……虽然我蒙恩拥有了多数人不曾拥有的力量,可一旦我的力量暴露,我将失去统御领地与臣民的权利。",
    "DATAW_child_birth_mage_events.0004.desc_unregulated_magic": "这意味着我是一名[mage|E]!太棒了!我拥有了别人梦寐以求的力量!",
    "DATAW_child_birth_mage_events.0004.desc_outro": "\n\n我身处[fade|E]之中,须得小心行事,[Concept('demon','Demons')|E]素来会试图附身未经训练的[Concept('mage','Mages')|E],但拥有这样的力量实在令人心潮澎湃。",
    "DATAW_child_birth_mage_events.0004.opt_rowdy_tranquil_solution": "我一定要试试用魔法 #EMP 现在#! #italic #EMP 现在#!#! #italic #EMP #bold 现在#!#!#!",
    "DATAW_child_birth_mage_events.0004.opt_rowdy_forced_conscription": "我一定要试试用魔法 #EMP 现在#! #italic #EMP 现在#!#! #italic #EMP #bold 现在#!#!#!",
    "DATAW_child_birth_mage_events.0004.opt_rowdy_persecution": "我一定要试试用魔法 #EMP 现在#! #italic #EMP 现在#!#! #italic #EMP #bold 现在#!#!#!",
    "DATAW_child_birth_mage_events.0004.opt_rowdy_circle": "我现在就要试着施个咒!附近没有圣殿骑士盯着!",
    "DATAW_child_birth_mage_events.0004.opt_rowdy_mage_rule": "我要跑出去,试着举起那块石头!",
    "DATAW_child_birth_mage_events.0004.opt_rowdy_unlanded_sages": "这肯定很好玩!我现在就要试试我的力量!",
    "DATAW_child_birth_mage_events.0004.opt_rowdy_unregulated_magic": "我要在玩耍的时候使用我的力量!别的孩子都会羡慕我的!",
    "DATAW_child_birth_mage_events.0004.opt_charming_tranquil_solution": "也许我可以运用我的力量,确保别人发现不了它们!",
    "DATAW_child_birth_mage_events.0004.opt_charming_forced_conscription": "也许我可以运用我的力量,确保别人发现不了它们!",
    "DATAW_child_birth_mage_events.0004.opt_charming_persecution": "也许我可以运用我的力量,确保别人发现不了它们!",
    "DATAW_child_birth_mage_events.0004.opt_charming_circle": "也许有种咒语能把我藏起来,躲开圣殿骑士和他们的议会。",
    "DATAW_child_birth_mage_events.0004.opt_charming_mage_rule": "我可以练习扮演一位接见使臣的统治者!",
    "DATAW_child_birth_mage_events.0004.opt_charming_unlanded_sages": "只要我表现得足够乖巧,说不定就能保住我的领地!",
    "DATAW_child_birth_mage_events.0004.opt_charming_unregulated_magic": "我已经等不及要跟朋友们展示我的力量了!他们一定会喜欢!",
    "DATAW_child_birth_mage_events.0004.opt_curious_tranquil_solution": "不知道这些力量是怎么运作的……或许我可以悄悄试试?",
    "DATAW_child_birth_mage_events.0004.opt_curious_forced_conscription": "不知道这些力量是怎么运作的……或许我可以悄悄试试?",
    "DATAW_child_birth_mage_events.0004.opt_curious_persecution": "不知道这些力量是怎么运作的……或许我可以悄悄试试?",
    "DATAW_child_birth_mage_events.0004.opt_curious_circle": "为什么有些人会成为法师,有些人却不会?",
    "DATAW_child_birth_mage_events.0004.opt_curious_mage_rule": "我在想……没有这些力量的孩子,心里是什么滋味?",
    "DATAW_child_birth_mage_events.0004.opt_curious_unlanded_sages": "法师不能当统治者,我很好奇这是为什么……",
    "DATAW_child_birth_mage_events.0004.opt_curious_unregulated_magic": "施咒是什么感觉呢?不知道我能不能试试。",
    "DATAW_child_birth_mage_events.0004.opt_pensive_tranquil_solution": "也许我可以读一本关于魔法的书,虽说可疑,却大有裨益。",
    "DATAW_child_birth_mage_events.0004.opt_pensive_forced_conscription": "也许我可以读一本关于魔法的书,虽说可疑,却大有裨益。",
    "DATAW_child_birth_mage_events.0004.opt_pensive_persecution": "也许我可以读一本关于魔法的书,虽说可疑,却大有裨益。",
    "DATAW_child_birth_mage_events.0004.opt_pensive_circle": "该去图书馆看看了!或者我可以承认自己的力量,前往议会。",
    "DATAW_child_birth_mage_events.0004.opt_pensive_mage_rule": "我应该去图书馆借几本关于魔法的书!",
    "DATAW_child_birth_mage_events.0004.opt_pensive_unlanded_sages": "我很好奇为什么不能既当法师又当统治者,我该读本书了解一下。",
    "DATAW_child_birth_mage_events.0004.opt_pensive_unregulated_magic": "去图书馆拿几本书似乎是个好主意。",
    "DATAW_child_birth_mage_events.0004.opt_bossy_tranquil_solution": "危险是危险,但我可以用魔法让别人听我的!",
    "DATAW_child_birth_mage_events.0004.opt_bossy_forced_conscription": "危险是危险,但我可以用魔法让别人听我的!",
    "DATAW_child_birth_mage_events.0004.opt_bossy_persecution": "危险是危险,但我可以用魔法让别人听我的!",
    "DATAW_child_birth_mage_events.0004.opt_bossy_circle": "我可以用我的魔法统治得更好!为什么人们就是不明白!",
    "DATAW_child_birth_mage_events.0004.opt_bossy_mage_rule": "我作为统治者的前途已然注定!多么有趣!",
    "DATAW_child_birth_mage_events.0004.opt_bossy_unlanded_sages": "我不能既当统治者又当法师,这太不公平了!",
    "DATAW_child_birth_mage_events.0004.opt_bossy_unregulated_magic": "我要用我的魔法统治整个游乐场!",
    # ---- coming of age ----
    "dataw_coming_of_age.1001.desc_child_unlanded_or_unregulated": "[educated_child.GetFirstName]已长大成人,却未受过任何魔法教育。虽然[educated_child.GetSheHe]或许可以寻求向既有议会求学,但[educated_child.GetHerHis]成长的岁月并未为[educated_child.GetHerHim]做好成为[mage|E]的准备。",
    "dataw_coming_of_age.1001.desc_child_conscription_or_persecution_or_tranquil": "尽管险阻重重,我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('educated_child'))]终于安然活到成年,[educated_child.GetHerHis]的能力始终未被发现。出生在一个迫害[educated_child.GetHerHis]同类之人的国度,[educated_child.GetFirstName]如今只能倚仗伶牙俐齿、狡黠机敏与过人的常识,以免[educated_child.GetHerHim]暴露,因为一旦暴露,后果立现而惨烈。或许[educated_child.GetFirstName]会离开[ROOT.Char.GetPrimaryTitle.GetBaseNameNoTier],前往一个以更慈悲之心对待[educated_child.GetHerHis]同类的土地。",
    "dataw_coming_of_age.1001.desc_child_circle": "这一天终于来了。[educated_child.GetFirstName]已长大成人,却未受过任何[dataw_magic|E]之道的教导。虽然对[educated_child.GetHerHis]魔法之力疏于关注很可能使[educated_child.GetHerHis]的力量免于暴露,却也使[educated_child.GetFirstName]未能学会善用[educated_child.GetSheHe]所拥有的力量。我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('educated_child'))]如今已是成年人,该由[educated_child.GetHerHim]自行设法明智地运用[educated_child.GetHerHis]力量,以免被圣殿骑士察觉。",
    "dataw_coming_of_age.1001.desc_child_mage_rule": "我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('educated_child'))]已长大成人,却未对[educated_child.GetHerHis]身为[mage|E]的人生做任何准备。如今我唯有寄望[educated_child.GetHerHis]天生的魔法亲和力足够强大,再加上在我的[ROOT.Char.Custom('GetRoom')]中长大的历练。",
    # ---- faith conversion ----
    "dataw_faith_conversion.1001.desc_persecution": "皈依[new_faith.GetName]意味着还要适应新的仪式与习俗。在[new_faith.GetNameNoTooltip]的诸多仪式之中,对[dataw_magic|E]及其应如何使用、法师的处置之道,亦各有不同看法——比如说,法师必须被处决或囚禁在远离尘世之处,任其自由行走实在太过危险。",
    "dataw_faith_conversion.1001.desc_tranquil": "皈依[new_faith.GetName]意味着还要适应新的仪式与习俗。在[new_faith.GetNameNoTooltip]的诸多仪式之中,对[dataw_magic|E]及其应如何使用、法师的处置之道,亦各有不同看法。法师是危险的,再多的防范也无法杜绝灾祸。每一名法师都必须强制施行[rite_of_tranquility|E],以永久确保所有人的安全。",
    "dataw_faith_conversion.1001.desc_circle": "皈依[new_faith.GetName]意味着还要适应新的仪式与习俗。在[new_faith.GetNameNoTooltip]的诸多仪式之中,对[dataw_magic|E]及其应如何使用、法师的处置之道,亦各有不同看法——比如说,法师必须与世隔绝,安顿在警惕的圣殿骑士监管之下的议会之中。若我的家人中有人显露魔法之力的迹象,我将被迫将他们送往[circle|E],或设法掩饰,而那将是风险极高的行径。",
    "dataw_faith_conversion.1001.desc_circle_had_unregulated_magic_or_mage_rule": "皈依[new_faith.GetName]意味着还要适应新的仪式与习俗。在[new_faith.GetNameNoTooltip]的诸多仪式之中,对[dataw_magic|E]及其应如何使用、法师的处置之道,亦各有不同看法——比如说,法师必须与世隔绝,安顿在警惕的圣殿骑士监管之下的议会之中。若我的家人中有人显露魔法之力的迹象,我将被迫将他们送往[circle|E],或设法掩饰,而那将是风险极高的行径。而且,法师不得有任何统治之权。",
    "dataw_faith_conversion.1001.desc_unlanded": "皈依[new_faith.GetName]意味着还要适应新的仪式与习俗。在[new_faith.GetNameNoTooltip]的诸多仪式之中,对魔法及其应如何使用、法师的处置之道,亦各有不同看法。",
    "dataw_faith_conversion.1001.desc_unlanded_sages_had_persecution_or_conscription_or_tranquil": "皈依[new_faith.GetName]意味着还要适应新的仪式与习俗。在[new_faith.GetNameNoTooltip]的诸多仪式之中。法师不再被视作须加管束的牲畜或危险工具——他们可以自由自在地过自己的生活。",
    "dataw_faith_conversion.1001.desc_unlanded_sages_had_circle": "皈依[new_faith.GetName]意味着还要适应新的仪式与习俗。在[new_faith.GetNameNoTooltip]的诸多仪式之中,对[dataw_magic|E]及其应如何使用、法师的处置之道,亦各有不同看法。法师不再被囚禁于议会之中,不再被敌视的圣殿骑士监押,不再活在安宁静仪的威胁之下。如今,法师可以自由研习魔法,免于迫害。",
    "dataw_faith_conversion.1001.desc_unlanded_sages_had_unregulated_magic_or_mage_rule": "皈依[new_faith.GetName]意味着还要适应新的仪式与习俗。在[new_faith.GetNameNoTooltip]的诸多仪式之中,对[dataw_magic|E]及其应如何使用、法师的处置之道,亦各有不同看法。虽然法师不会被公然囚禁或排斥于社会之外,但他们不得拥有任何统治之权。",
    "dataw_faith_conversion.1001.desc_unregulated": "皈依[new_faith.GetName]意味着还要适应新的仪式与习俗。在[new_faith.GetNameNoTooltip]的诸多仪式之中,对[dataw_magic|E]及其应如何使用、法师的处置之道,亦各有不同看法。在[new_faith.GetNameNoTooltip]的教义下,法师被视为与凡俗同胞无异的统治之才。",
    "dataw_faith_conversion.1001.desc_unregulated_had_mage_rule": "皈依[new_faith.GetName]意味着还要适应新的仪式与习俗。在[new_faith.GetNameNoTooltip]的诸多仪式之中,对[dataw_magic|E]及其应如何使用、法师的处置之道,亦各有不同看法。在[new_faith.GetNameNoTooltip]的教义下,法师被视为与凡俗同胞无异的统治之才。虽然法师并非唯一可以统治之人,但至少他们被允许如此,而不像其他蒙昧的信仰那样。",
    "dataw_faith_conversion.1001.desc_mage_rule": "皈依[new_faith.GetName]意味着还要适应新的仪式与习俗。在[new_faith.GetNameNoTooltip]的诸多仪式之中,对[dataw_magic|E]及其应如何使用、法师的处置之道,亦各有不同看法。在[new_faith.GetNameNoTooltip]的教义下,法师被视为能够统治之人,因此若我的家人中有人未能展露魔法之力,便会被视作下等人,只配如无天赋的平民一般侍奉他人。",
    "dataw_faith_conversion.1001.desc_conscription": "皈依[new_faith.GetName]意味着还要适应新的仪式与习俗。在[new_faith.GetNameNoTooltip]的诸多仪式之中,对[dataw_magic|E]及其应如何使用、法师的处置之道,亦各有不同看法。在[new_faith.GetNameNoTooltip]的教义下,法师须如牲畜般对待,只配侍奉他人,永无统治之权,其力量只可用来造福国邦。",
    # ---- interactions ----
    "I_AM_A_GREY_WARDEN": "我是一名[grey_warden|E]: $VALUE|=+0$",
    "THEY_ARE_A_GREY_WARDEN": "[secondary_recipient.GetShortUINameNoTooltip]是一名[grey_warden|E]: $VALUE|=+0$",
    "I_AM_A_ELF": "我是一名[elvhen|E]: $VALUE|=+0$",
    "THEY_ARE_A_ELF": "[secondary_recipient.GetShortUINameNoTooltip]是一名[elvhen|E]: $VALUE|=+0$",
    "I_AM_A_HUMAN": "我是一名[human|E]: $VALUE|=+0$",
    "THEY_ARE_A_HUMAN": "[secondary_recipient.GetShortUINameNoTooltip]是一名[human|E]: $VALUE|=+0$",
}


def esc(v):
    """真实换行统一转为 CK3 字面 \\n 转义（BOM/CRLF 铁律配套）"""
    return v.replace('\r', '').replace('\n', '\\n')


def gen(src_path, dst_path):
    en, en_order = read_map(src_path)
    lines = ['l_simp_chinese:']
    missing = []
    for k in en_order:
        if k in TR:
            lines.append(f' {k}: "{esc(TR[k])}"')
        else:
            missing.append(k)
    out = ('\r\n'.join(lines) + '\r\n').encode('utf-8')
    out = b'\xef\xbb\xbf' + out
    open(dst_path, 'wb').write(out)
    print(f"写入 {os.path.basename(dst_path)}: {len(lines)} 行, 缺译={len(missing)}")
    if missing:
        print("  缺译键:", missing)


def main():
    gen(EN_CBM, ZH_CBM)
    gen(EN_INT, ZH_INT)


if __name__ == '__main__':
    main()
