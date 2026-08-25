#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DATAW 其余 245 键翻译合并脚本（多文件）
- 键格式: "相对EN路径||键名"（与 dataw_rest_missing.json 一致）
- 按 EN 顺序输出: 已有键保留原值, 缺失键用本脚本翻译字典
- 保留: BOM + CRLF + 文件头
- 纯脚本键/格式串/空值: 原样复制
"""
import os, re

ROOT = r"D:/practice(练习)/web/Dragon-Age-Thedas-at-War---Chinese-Translate/Dragon-Age-Thedas-at-War---Chinese-Translate"
EN_ROOT = r"D:/steam/steamapps/workshop/content/1158310/3767974559/localization/replace/english"
ZH_ROOT = os.path.join(ROOT, "localization/replace/simp_chinese")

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
    """CK3 重复键=后者覆盖（游戏实际生效最后定义）"""
    raw = open(path, 'rb').read()
    bom = raw[:3] == b'\xef\xbb\xbf'
    text = (raw[3:] if bom else raw).decode('utf-8')
    d, order = {}, []
    for ln in text.split('\r\n' if '\r\n' in text else '\n'):
        p = parse(ln)
        if p:
            if p[0] not in d:
                order.append(p[0])
            d[p[0]] = p[1]
    return d, order, bom


# ============ 245 个缺失键的翻译 ============
TR = {
    # ---------------- DATAW_artifacts_loc (3) ----------------
    "DATAW/DATAW_artifacts_loc_l_english.yml||song_of_the_marshes_desc":
        "「沼泽之歌」是一柄以银钢锻造的单手斧，作为西里亚尼人民的象征，由鲁·马尔谢特领主亲手铸成，为他日后的统治做准备。他的人民称他为沼泽中的真王，但他还不是王。\\n\\n「王」鲁明白，除非他们挣脱巨龙之颚的钳制，否则他成不了王，他的人民也得不到自由。手握战斧，鲁已准备好与强大的奥莱帝国开战。",
    "DATAW/DATAW_artifacts_loc_l_english.yml||the_dragons_toe_desc":
        "一件形似利爪的奇异物件，是农夫们在提拉珊边缘采摘蘑菇时发现的。据描述，它「黑如罪孽，长如小臂，锐如冬日阳光，上刻无法辨认的符文」。自展出以来，它便被称作「龙之趾」。有人猜测它是第二次[blight|E]的遗物，可能与[archdemon|E]扎齐克尔有关。",
    "DATAW/DATAW_artifacts_loc_l_english.yml||evanura_desc":
        "由工匠之神的至高守护者为第一位翡翠骑士马塔林所铸，剑刃后部刻有一段铭文：\\n「朱恩的使者所铸的埃瓦努拉，将屹立对抗达尔之敌；一旦由马塔林传予其剑之传人，埃瓦努拉将斩杀一切阻挠者，记住我的话。」",

    # ---------------- DATAW_bookmark_loc (2) ----------------
    "DATAW/DATAW_bookmark_loc_l_english.yml||bookmark_ignace":
        "西布雷西利安森林的科梅斯·伊格纳斯",
    "DATAW/DATAW_bookmark_loc_l_english.yml||bookmark_ignace_desc":
        "自孩提时代起，伊格纳斯便痴迷于自己族裔的历史。想到强大的特文特帝国曾统御整个[thedas|E]，这念头至今仍激励着他在日常追求中前行。他期盼有朝一日能让特文特重拾昔日荣光，夺回费罗登与奥莱的土地。他心知肚明，征服[thedas|E]的宏愿或许终其一生也难以实现，但在试图逃离故土、穿过一面[Glossary('eluvian','Eluvian_GLOSS')]而置身布雷西利安森林之后，他确信，代表特文特帝国夺取费罗登确是他的宿命。\\n\\n#!#bold伊格纳斯是野心的化身，他绝不容许任何事物阻碍他达成目标。这名卑微的特文特背教者，是否有能力让他的计划如愿以偿？",

    # ---------------- DATAW_buildings_loc (4) ----------------
    "DATAW/DATAW_buildings_loc_l_english.yml||building_type_dustytop_fort_01":
        "灰顶堡",
    "DATAW/DATAW_buildings_loc_l_english.yml||building_type_dustytop_fort_01_desc":
        "这座不起眼的堡垒以灰尘遍布而闻名。",
    # building_dustytop_fort_01 / _desc: $var$ 引用 -> SCRIPT_COPY

    # ---------------- DATAW_council (4) ----------------
    "DATAW/DATAW_council_l_english.yml||STEWARD_PROMOTE_CULTURE_BRECILIAN_ELVHEN":
        "达利许定居行动",
    "DATAW/DATAW_council_l_english.yml||CHAPLAIN_CONVERT_FAITH_BRECILIAN_ELVHEN":
        "达利许定居行动",
    "DATAW/DATAW_council_l_english.yml||STEWARD_PROMOTE_CULTURE_AUTOMATIC_BRECILIAN_ELVHEN":
        "被迫流离",
    "DATAW/DATAW_council_l_english.yml||CHAPLAIN_CONVERT_FAITH_AUTOMATIC_BRECILIAN_ELVHEN":
        "被迫流离",

    # ---------------- DATAW_court_positions (10) ----------------
    "DATAW/DATAW_court_positions_l_english.yml||culture_allows_master_assassin":
        "其[culture|E]：\\n$BULLET$拥有[GetCultureTradition('tradition_vir_tanadahl').GetName][core_tenet|E]",
    "DATAW/DATAW_court_positions_l_english.yml||magical_prowess_value_breakdown_base":
        "基础：#high [Character.MakeScope.ScriptValue('base_magical_prowess_value')|0]#!",
    "DATAW/DATAW_court_positions_l_english.yml||magical_resistance_value_breakdown_base":
        "基础：#high [Character.MakeScope.ScriptValue('base_magical_resistance_value')|0]#!",
    # jank_magical_prowess_desc(空)/*_title/纯token键 -> SCRIPT_COPY

    # ---------------- DATAW_court_visuals (6) ----------------
    "DATAW/DATAW_court_visuals_l_english.yml||COURT_VISUAL_TEVINTERCOURTSANDSTONE1_TITLE":
        "皇帝的要塞",
    "DATAW/DATAW_court_visuals_l_english.yml||COURT_VISUAL_TEVINTERCOURTSANDSTONE1_DESC":
        "这座宫廷以塞达斯西南部典型的石灰岩筑成，在帝国漫长而血腥的历史中，无疑见证过无数裁决。",
    "DATAW/DATAW_court_visuals_l_english.yml||COURT_VISUAL_TEVINTERCOURTSANDSTONE2_TITLE":
        "皇帝的要塞",
    "DATAW/DATAW_court_visuals_l_english.yml||COURT_VISUAL_TEVINTERCOURTSANDSTONE2_DESC":
        "这座宫廷以塞达斯西南部典型的石灰岩筑成，在帝国漫长而血腥的历史中，无疑见证过无数裁决。",
    "DATAW/DATAW_court_visuals_l_english.yml||COURT_VISUAL_TEVINTERCOURTSANDSTONE3_TITLE":
        "皇帝的要塞",
    "DATAW/DATAW_court_visuals_l_english.yml||COURT_VISUAL_TEVINTERCOURTSANDSTONE3_DESC":
        "这座宫廷以塞达斯西南部典型的石灰岩筑成，在帝国漫长而血腥的历史中，无疑见证过无数裁决。",

    # ---------------- DATAW_death_reasons (1) ----------------
    "DATAW/DATAW_death_reasons_l_english.yml||death_the_calling":
        "在听到[the_calling|E]后踏入深路",

    # ---------------- DATAW_major_decisions (20) ----------------
    "DATAW/DATAW_decisions/DATAW_major_decisions_l_english.yml||DATAW_subjugate_brecilian_forest_desc":
        "当我们的家族定居于这片遥远的土地——一片由信奉精魂的暴戾蛮族所居之地时，我们的未来似乎黯淡无光。其中一个部落见识了我们的魔法天赋，便推举南特里乌斯为首领来统率他们，但我们的家族似乎注定要归于湮没、销声匿迹，被那些自称「布雷西利安人」的南方蛮族吞并。然而我们非但幸存下来，还兴旺昌盛，如今更统治着那些图谋我们覆灭的精魂崇拜者。布雷西利安森林属于我们，且已属我们久到无人能否认这一主张。现在，布雷西利安人将在专制公国的统治下被驯服，无论它距帝国多么遥远；唯有蛮族看待我们的眼光，才将最终决定他们是桀骜不驯的臣民与否。",
    "DATAW/DATAW_decisions/DATAW_major_decisions_l_english.yml||major_decisions.2442.desc":
        "在阿瓦尔人之中，信仰与文化向来意味着同一回事。\\n\\n提尔达·亮斧率领部族进入群山的传说，雄鹰在险峻的霜背山脉寻得科斯之心的传说——诸神与阿瓦尔人的故事总是并辔相传，彼此交融，直至浑然一体。\\n\\n而今天，这一事实必须改变。\\n\\n我们对诸神的崇拜使我们彻底孤立，成为除自己之外人人憎恶的目标。若想生存，我们必须改变，必须效仿我们中的一员——马费拉斯——曾经做过的事，追随造物主与他的新娘。\\n\\n今天，阿瓦尔人团结如一，Hen Wlad Fy Nhadau（我父辈的土地），不为天空女士的荣光，不为哈孔·冬息，只为造物主与他的新娘。\\n\\n「勿要绝望，」她说，「你的背叛为造物主所佑，使我重归他的身侧。」",
    "DATAW/DATAW_decisions/DATAW_major_decisions_l_english.yml||DATAW_korcari_conquest_of_hinterlands_decision":
        "荒野之外",
    "DATAW/DATAW_decisions/DATAW_major_decisions_l_english.yml||DATAW_korcari_conquest_of_hinterlands_decision_desc":
        "在遥远的过去，我们的人民在荒野与内陆之间自由迁徙。但奥斯特加的修筑，以不自然的方式切断了我族通往这片沃土的道路，而那位可怖的[GetScriptedCharacterByHistoryID('alamarri0202').GetFirstName]在第二次枯潮期间又挫败了我们收复祖地的企图。如今，随着我们的领地在此地区不断扩张，我们正站在纠正这桩古老冤屈的位置上，终于可以一劳永逸地驳斥克莱恩人的主张。",
    "DATAW/DATAW_decisions/DATAW_major_decisions_l_english.yml||DATAW_korcari_conquest_of_hinterlands_decision_confirm":
        "内陆有了新主人！",
    "DATAW/DATAW_decisions/DATAW_major_decisions_l_english.yml||DATAW_korcari_conquest_of_hinterlands_decision_tooltip":
        "[GetTitleByKey('k_hinterlands').GetBaseNameNoTier]之地成为[GetTitleByKey('k_korcari_wilds').GetBaseNameNoTier]的[de_jure|E]一部分",
    "DATAW/DATAW_decisions/DATAW_major_decisions_l_english.yml||DATAW_unite_brecilian_forest_elvhen_decision":
        "精灵的新家园",
    "DATAW/DATAW_decisions/DATAW_major_decisions_l_english.yml||DATAW_unite_brecilian_forest_elvhen_decision_desc":
        "自阿尔拉森陨落、我们随后沦为法师领主的奴隶以来，我们精灵始终处于岌岌可危的境地。我们失去了自己的语言、文化与信仰，直到沙坦起义并随后参与安德拉丝特的崇高远征，我们才获得达尔。然而我们的处境依旧风雨飘摇。\\n\\n#!在[GetTitleByKey('k_brecilian_forest').GetBaseNameNoTier]，帷幕稀薄，林木狂野，正如昔日的阿尔拉森。若能清除此地的土著蛮族，我们便可将其据为己有，巩固我们岌岌可危的地位。",
    "DATAW/DATAW_decisions/DATAW_major_decisions_l_english.yml||DATAW_unite_brecilian_forest_elvhen_decision_confirm":
        "此处将崛起一个崭新的精灵国度",
    "DATAW/DATAW_decisions/DATAW_major_decisions_l_english.yml||DATAW_unite_brecilian_forest_elvhen_decision_tooltip":
        "在[GetTitleByKey('k_brecilian_forest').GetBaseNameNoTier]为[GetCulturePillar('heritage_elvhen').GetName]建立一个新家园",
    "DATAW/DATAW_decisions/DATAW_major_decisions_l_english.yml||elvhen_brecilian_ruler_tt":
        "[GetTitleByKey('k_brecilian_forest').GetBaseNameNoTier]中的所有统治者皆为[GetCulturePillar('heritage_elvhen').GetName][heritage|E]文化",
    "DATAW/DATAW_decisions/DATAW_major_decisions_l_english.yml||DATAW_consolidate_brecilian_forest_elvhen":
        "承先人之志",
    "DATAW/DATAW_decisions/DATAW_major_decisions_l_english.yml||DATAW_consolidate_brecilian_forest_elvhen_desc":
        "我们或许已在[GetTitleByKey('k_brecilian_forest').GetBaseNameNoTier]之地创建了新家园，但收复失地的梦想仍未实现。森林依旧狂野未驯。与此同时，我们对森林的文化主导地位尚未完全确立。若想真正继承先祖的衣钵，我们必须确保这项新事业建立在坚实的地基之上。唯有如此，收复阿尔拉森之失的工作才能开始。",
    "DATAW/DATAW_decisions/DATAW_major_decisions_l_english.yml||DATAW_consolidate_brecilian_forest_elvhen_confirm":
        "巩固新精灵王国",
    "DATAW/DATAW_decisions/DATAW_major_decisions_l_english.yml||DATAW_consolidate_brecilian_forest_elvhen_tooltip":
        "静眠之林如今是我们的家园",
    "DATAW/DATAW_decisions/DATAW_major_decisions_l_english.yml||DATAW_consolidate_elvhen_county_culture_tt":
        "[GetGeographicalRegion('world_ferelden_brecilian_forest').GetName]中的所有[counties|E]皆为[GetCulturePillar('heritage_elvhen').GetName][heritage|E]文化",
    "DATAW/DATAW_decisions/DATAW_major_decisions_l_english.yml||DATAW_consolidate_elvhen_county_religion_tt":
        "[GetGeographicalRegion('world_ferelden_brecilian_forest').GetName]中的所有[counties|E]皆信奉[GetReligionByKey('elven_paganism_religion').GetAdjective]信仰，或为[GetFaithByKey('dalish_chantry').GetName]",
    "DATAW/DATAW_decisions/DATAW_major_decisions_l_english.yml||DATAW_consolidate_elvhen_county_religion_partial_tt":
        "[GetGeographicalRegion('world_ferelden_brecilian_forest').GetName]中至少 60% 的[counties|E]信奉[GetReligionByKey('elven_paganism_religion').GetAdjective]信仰，或为[GetFaithByKey('dalish_chantry').GetName]",
    "DATAW/DATAW_decisions/DATAW_major_decisions_l_english.yml||DATAW_consolidate_elvhen_county_culture_partial_tt":
        "[GetGeographicalRegion('world_ferelden_brecilian_forest').GetName]中至少 70% 的[counties|E]为[GetCulturePillar('heritage_elvhen').GetName][heritage|E]文化",
    "DATAW/DATAW_decisions/DATAW_major_decisions_l_english.yml||DATAW_co_existance_brecilian_elvhen_tt":
        "你已选择与布雷西利安人共存",

    # ---------------- DATAW_minor_decisions (7) ----------------
    "DATAW/DATAW_decisions/DATAW_minor_decisions_l_english.yml||consult_elders_tooltip":
        "向长者求教",
    "DATAW/DATAW_decisions/DATAW_minor_decisions_l_english.yml||DATAW_minor_decision.0624.opt.b":
        "遗憾的是，[elder.GetSheHe]说得有道理。",
    "DATAW/DATAW_decisions/DATAW_minor_decisions_l_english.yml||DATAW_join_the_circle_decision":
        "加入法师之环",
    "DATAW/DATAW_decisions/DATAW_minor_decisions_l_english.yml||DATAW_join_the_circle_decision_tooltip":
        "加入法师之环",
    "DATAW/DATAW_decisions/DATAW_minor_decisions_l_english.yml||DATAW_join_the_circle_decision_desc":
        "我厌倦了隐藏自己的魔法才能——是时候坦白我的[dataw_magic|E]，前往[circle|E]了。",
    "DATAW/DATAW_decisions/DATAW_minor_decisions_l_english.yml||DATAW_join_the_circle_decision_confirm":
        "我将加入法师之环。",
    "DATAW/DATAW_decisions/DATAW_minor_decisions_l_english.yml||DATAW_join_the_circle_decision_deny":
        "我将保持自由[mage|E]之身。",

    # ---------------- DATAW_building_decisions_events (1) ----------------
    "DATAW/DATAW_events/DATAW_building_decisions_events_l_english.yml||DATAW_building_decision.0101.desc":
        "当我进入达尔努瓦镇，立刻看到一群农民挤在科迪勒斯广场，那里似乎搭起了许多摊位，出售双足飞龙尸体的各个部位——无疑取自附近的墓地，那正是这些野兽度过最后时日的地方。一名商人向我走来，开始她那无疑演练得炉火纯青的推销话术。「您好！您有兴趣买一只双足飞龙爪吗？或许一片飞龙鳞？还是说，您更想要*压轴好戏*——一颗飞龙颅骨？」",

    # ---------------- DATAW_caedmon_story_events (6) ----------------
    "DATAW/DATAW_events/DATAW_caedmon_story_events_l_english.yml||Must_be_of_clayne_descent":
        "必须为克莱恩后裔",
    "DATAW/DATAW_events/DATAW_caedmon_story_events_l_english.yml||struggle_secure_fereldan_foothold_empire_tt":
        "你[hold|E]有非[GetTitleByKey('e_ferelden').GetNameNoTier]的[empire|E][title|E]",
    "DATAW/DATAW_events/DATAW_caedmon_story_events_l_english.yml||struggle_uninvolved_or_external_tt":
        "你的[capital|E]位于[GetGeographicalRegion('world_ferelden').GetName][region|E]之外",
    "DATAW/DATAW_events/DATAW_caedmon_story_events_l_english.yml||struggle_secure_fereldan_foothold_outsider_tt":
        "你在[GetGeographicalRegion('custom_fereldan_struggle').GetName][region|E]中至少[hold|E]有 #Z [SCOPE.ScriptValue('struggle_secure_fereldan_foothold_outsider_target_percent_value')|0]%#! 的[counties|E]（当前：[SCOPE.ScriptValue('struggle_secure_fereldan_foothold_outsider_percent_value')|0]%）\\n",
    "DATAW/DATAW_events/DATAW_caedmon_story_events_l_english.yml||secure_fereldan_foothold_decision_desc":
        "自马费拉斯统治结束后该地区分崩离析以来，费罗登一直是最不济时动荡不安的邻居、最糟糕时敌意四伏的宿敌。科迪勒斯一世曾在第二次[blight|E]期间竭尽全力援助平民对抗[darkspawn|E]，但时至今日，纷争与冲突依旧困扰着犬领之地。\\n\\n对[andraste|E]的故土而言，这种状态不可接受。将其纳入瓦勒罗奥的统治之下，我们便能稳定该地区，让朝圣者与当地居民都更加安全，同时也能提升我们自身的威望。",
    "DATAW/DATAW_events/DATAW_caedmon_story_events_l_english.yml||subdue_the_dog_lords_decision_title":
        "降服犬领",

    # ---------------- DATAW_chasind_flavor_events (1) ----------------
    "DATAW/DATAW_events/DATAW_chasind_flavor_events_l_english.yml||DATAW_chasind_flavor_travel.1.desc":
        "当我和随从们在路边客栈歇脚时，我注意到一对旅人正激动地争论着什么。客栈足够热闹，若不是他们口音毫无疑问是[GetCultureByKey('mareschois').GetName]，他们的争吵本不会引起我的注意。\\n\\n「沼泽民与其他人一样，都是[GetCultureByKey('orlesian').GetName]！」第一个男人[angry_mareschois_man.GetFirstName]说道。「我们不都是[GetCultureByKey('ciriane').GetCollectiveNoun]的后裔吗？仅仅因为我们保留了一些旧日习俗，并不意味着我们就成了完全不同的文化！」\\n\\n「你知道我们从未完全向[GetTitleByKey('c_val_royeaux').GetBaseNameNoTier]屈膝，」他的同伴[angry_mareschois_man_1.GetFirstName]坚持道。「即使在伊索拉斯时代，沼泽也从未真正认同他宏大的统一。而后来，我们又何曾投身德拉孔的国家建设？奥莱的其余部分已将我们抛在身后，变成了不同的样子——我们才是旧文化的最后守护者！」\\n\\n「那只是说明我们对最新潮流接受得慢了些，」[angry_mareschois_man.GetFirstName]反驳道。「传统本身没有错——错的是假装这让我们与其他同胞格格不入。与奥莱身份疏远又能带来什么好处？」\\n\\n我大声清了清嗓子，插话进去。",

    # ---------------- DATAW_ciriane_rebellion_events (47) ----------------
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||DATAW_ciriane_retaliation_early_cause_tt":
        "由于时局特殊、机会转瞬即逝，一支由沼泽民与本地部落组成的军队应运而生，前来助你！#!",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.3006.desc":
        "一名名叫[ancudor.GetFirstName]的精锐战士，在我与他的一场秘密会面中现身。\\n\\n#italic「我会尽量不占用您太多时间，陛下，」安库多尔开口道。「我是安库多尔·马尔谢特，鲁·马尔谢特的同父异母兄弟。我们共享同一位父亲，尽管鲜有人知。按理说，当您击败叛军公爵后，我应当成为纳哈辛的新任公爵。」#!\\n\\n此人的名声使他看起来像是能成为忠臣，但他的才能尚未经受考验。无从判断他会成为一位能干的统治者，还是只是一个有用的傀儡。",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.3703.g.desc":
        "当我站在议臣们面前，考虑着是否要领导一场叛乱的选项时，我听到议事厅的门被推开了。一名仆人给我送来一封信，声称我应当立即阅读。我迅速展开信笺，却发现了有史以来最大的惊喜在等着我。\\n\\n#italic「[GetGeographicalRegion('custom_mareschois_population').GetName]已奉[orlais.GetTitleAsNameNoTooltip]之命获得独立」#!。话音未落，我自己都还没来得及真正消化这个消息的含义。每一位议臣都爆发出欢呼，向我道贺，而我甚至无法理解这一进展。\\n\\n待我从这令人难以置信的消息中回过神来，我也与身边的人一同欢呼大笑。如今我们无需备战，而是要准备作为一个独立的民族，如我们所愿地行事。\\n\\n#N 终于，纳哈辛的人民只需为自己操心，团结一致，抵御未来任何可能加害于我们的人。#!",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.3704_t_early_war":
        "提早的召唤",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.3704_t_early_vassalization":
        "被迫出手",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.3704_t_early_dissolved":
        "破灭的牵制",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.3704_desc_early_war":
        "战争已降临帝国。比任何人预料的都更早，达尔与奥莱正在征召军队，相互进军。\\n\\n如今，我们独立的时刻到了——比我预想的更早。人民听闻消息后群情激奋，已开始在我身后动员起来。\\n\\n#bold 准备工作或许尚未就绪，但我相信我们会成功。#!",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.3704_desc_early_vassalization":
        "今日清晨，我的整座宫廷陷入狂乱。平民愤慨，朝臣震惊……混乱攫住了我的都城，直到我抓住我的[ROOT.Char.Custom2('RelationToMeShort', SCOPE.sC('messenger'))][messenger.GetShortUIName]，才得知这场恐慌的缘由。\\n\\n#bold 达尔已接受成为奥莱的封臣。许多人翘首以盼的牵制不会来了。#!\\n\\n纳哈辛的各个角落已能看到平民在动员。许多人相信，若马雷斯乔瓦人渴望独立，就必须即刻行动。我只需一声令下。",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.3704_desc_early_dissolved":
        "#bold 达尔已经崩溃。#!\\n\\n我们曾指望借以牵制帝国的精灵已陷入内讧，将无力对[GetTitleByKey('c_val_royeaux').GetBaseNameNoTier]组织起有效兵力。\\n\\n这使我的都城乃至整个纳哈辛陷入狂乱。\\n\\n许多人渴望独立。许多人相信，若我们不立即行动，奥莱只会日益强大，尤其是在达尔已不复存在的如今。",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.3704_opt_a_early_war":
        "现在，我们进军讨伐那群涂脂抹粉的蠢货",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.3704_opt_a_early_vassalization":
        "开战吧。为了自由，机不可失",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.3704_opt_a_early_dissolved":
        "征召军队。为了独立，我们必须即刻行动",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.3704_opt_b_early_war":
        "我尚未准备就绪。此刻宣战将招致我们的灭亡",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.3704_opt_b_early_vassalization":
        "失去了牵制，此举必败无疑",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.3704_opt_b_early_dissolved":
        "失去了牵制，此举必败无疑",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.3806.desc":
        "[augur.GetName]走向我的王座，在开口前深深鞠躬。\\n\\n#italic「大人，我作为您忠贞的战士已有些时日。但近来，我发现自己一心想着回归真正的信仰。我恳请您建立一个神圣骑士团。」#!",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||CIRIANE_REBELLION_SIDE_ORLAIS_POINTS":
        "支持奥莱的点数：",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||CIRIANE_REBELLION_SIDE_ORLAIS_VICTORIES":
        "为奥莱赢得的胜利次数：",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||CIRIANE_REBELLION_SIDE_ORLAIS_WAR":
        "为奥莱赢得的战争次数：",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4002.o.desc":
        "阴云密布的天空下，一名骑着灰白战马的骑手朝我的城堡而来。这是[orlais.GetTitleAsNameNoTooltip]的信使，很快我便能知晓，我的人民是否将被卷入精灵与人类的愚蠢纷争。\\n\\n卷轴递到我手中，我满怀期待地展开。羊皮纸上只写着一个词：\\n\\n#italic #N「OUI」#!#!",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4002.n.desc":
        "阴云密布的天空下，一名骑着灰白战马的骑手朝我的城堡而来。这是[orlais.GetTitleAsNameNoTooltip]的信使，很快我便能知晓，我的人民是否将被卷入精灵与人类的愚蠢纷争。\\n\\n卷轴递到我手中，我满怀期待地展开。羊皮纸上只写着一个词：\\n\\n#italic #N「NON」#!#!",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4099.desc":
        "木已成舟。自从[orlais.GetTitleAsNameNoTooltip][orlais.GetFirstName]得知西里亚尼人的叛乱图谋，怒火便不断升温。这是对帝国的威胁，不容忽视。\\n\\n尽管[orlais.GetSheHe]感激你此前的支持，但如今[orlais.GetSheHe]要求你向[orlais.GetHerHim]和奥莱重新宣誓效忠，当然，还要你继续协助铲除这些卑劣之徒。\\n\\n#italic「当然，我的君主。我，[GetPlayer.GetName]，在此发誓，必当在生死与尘世荣辱之事上，忠于正统的[orlais.GetTitleAsNameNoTooltip][orlais.GetFirstName]。」#!",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4100.desc":
        "木已成舟。自从[orlais.GetTitleAsNameNoTooltip][orlais.GetFirstName]得知西里亚尼人的叛乱图谋，怒火便不断升温。这是对帝国的威胁，不容忽视。\\n\\n尽管[orlais.GetSheHe]感激你此前的支持，但如今[orlais.GetSheHe]要求你向[orlais.GetHerHim]和奥莱重新宣誓效忠，当然，还要你继续协助铲除这些卑劣之徒。\\n\\n#italic「当然，我的君主。我，[GetPlayer.GetName]，在此发誓，必当在生死与尘世荣辱之事上，忠于正统的[orlais.GetTitleAsNameNoTooltip][orlais.GetFirstName]。」#!",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4101.desc":
        "我微笑着重读手中的投降书。大功告成。塞罗与阿利翁别无选择，只能向帝国的威势俯首称臣。\\n\\n#italic「不」#!，我想，#italic「是向我」#!。是我成就了这一切，[orlais.GetTitleAsNameNoTooltip]必定再也不会怀疑我的忠诚。\\n\\n将他们踩在脚下，西方很快便能安定下来。当然，或许还会有小股叛乱，但它们将迅速而严厉地被镇压。\\n\\n#italic「赞颂造物主，这一切很快就会了结。」",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4102.desc":
        "你再次抚平羊皮纸。无论你重读多少次、揉皱多少次、又扔掉多少次，事实都不会改变。\\n\\n#N 败了。#!\\n\\n我们怎么可能输给西部那群自命不凡的叛乱者？他们怎能抵挡帝国的威势？\\n\\n#italic「造物主啊，我们只是走在您指引的道路上，您为何要抛弃我们？」#!\\n\\n[orlais.GetTitleAsNameNoTooltip][orlais.GetFirstName]绝不会原谅这次失败；你心知肚明。",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4103.desc":
        "你又一次坐在房间里，手中攥着一张揉皱的羊皮纸。这已经是第几张了？这封消息你读了又读。\\n\\n报告告知你，你自己的人民中爆发了叛乱。他们称你为僭越者、暴君、恶魔，还有更难听的。\\n\\n他们不再参与你的战争，也不再承认你或帝国是他们的统治者。你愤然将羊皮纸掷入燃烧的壁炉。\\n\\n#N #italic「那就这样吧。」#!#!",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4106.desc":
        "你跪在冰冷坚硬的地板上。[orlais.GetTitleAsNameNoTooltip]以[orlais.GetHerHis]全部的威势站在你面前。终于，你等到了这份认可。为了这份荣耀，一切都值得。\\n\\n[orlais.GetTitleAsNameNoTooltip]发表了一场盛大演说，向[orlais.GetHerHis]的宫廷细数你的丰功伟绩。人群听闻你如何襄助帝国，响起窃窃私语、惊叹的吸气声、欢呼与掌声。\\n\\n最后，[orlais.GetTitleAsNameNoTooltip]命你起身。尽管双膝此刻已然僵硬，你还是做到了。[orlais.GetTitleAsNameNoTooltip]示意两名仆人，他们抬着一口装饰华丽的大箱子向你走来。\\n\\n仆人打开箱子，大厅里响起此起彼伏的议论与惊叹。箱中放着一件专为你打造的新甲胄。\\n\\n#italic「谢谢您。我将以您的名义，荣耀地使用它。」#!",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4151.desc":
        "我的利刃没入袭击者的颈项，他措手不及。几乎来不及反应，[assassin.GetSheHe]便挣扎着想要反击，却被轻易制住，[assassin.GetSheHe]随即死去，鲜血自颈部喷涌而出。\\n\\n当我审视尸体时，我的侍卫[bodyguard.GetName]听到死亡之声走进房间。\\n\\n#italic「我的公爵！很抱歉让那家伙溜了进来！我很高兴您及时制住了他！#!\\n\\n当我们凑近查看尸体，最终发现一张以古西里亚尼语写成的字条，大意是：#italic 夜刃，当索米萨里安在黑暗中光芒最盛之时，窗户将为你敞开，去击杀沼泽叛徒。藏匿于沼泽者相信你能完成此事，因为我们都在对抗沼泽叛徒。#!\\n\\n看来这名刺客出自一个自称「藏匿于沼泽者」的组织。这个秘密组织似乎一心要置我于死地，天知道他们的势力遍及何方。无疑，另一名爪牙就潜伏在附近，藏身于我的朝臣之中。找出他将极为有用。",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4151.a_tt":
        "对「藏匿于沼泽者」的追猎现在开始。#italic 明智之举是在你的封臣与朝臣中搜寻，因为 #N 任何人都可能隐藏着身为阴谋者一员的危险秘密。#!#!",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4152.desc.b":
        "这是一封以古西里亚尼语写成的信，我的朝臣中没有人记得有人送过这封信。经过一番辛苦翻译，我明白了：一个自称「藏匿于沼泽者」的组织，希望对抗奥莱，将纳哈辛从帝国的统治下解放出来，而他们希望我助其一臂之力。他们以太阳与月亮女王索米萨里安之名起誓，这一事实只说明他们对教会的教规同样毫不在意，或许是因为与[GetTitleByKey('c_val_royeaux').GetBaseNameNoTier]的瓜葛。\\n\\n#N 现在，我只需准备我的答复。#!",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4153.r.d_tt":
        "[maa.GetName]遭「藏匿于沼泽者」破坏",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4153.r.1_tt":
        "[maa.GetName]被「藏匿于沼泽者」破坏一级",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4153.r.2_tt":
        "[maa.GetName]被「藏匿于沼泽者」破坏两级",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4153.e_tt":
        "对「藏匿于沼泽者」的追猎现在开始。",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4154.desc":
        "好吧，这真是尴尬。\\n\\n你今天早上收到的信，来自纳哈辛的[nahashin.GetTitleAsNameNoTooltip][nahashin.GetFirstName]本人。信中要求立即停止你对该公国的破坏企图，因为这样做只会削弱「藏匿于沼泽者」。",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4155.desc.a.ms":
        "然而，这次离开人世间的转变却笼罩在谜团之中。许多人说，[nahashin_past_holder.GetSheHe]是被一个自称「藏匿于沼泽者」的组织所杀，那是纳哈辛争取脱离奥莱独立之事业的强硬秘密支持者。\\n\\n",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4156.desc":
        "#color_goldy_yellow #italic 就像狩猎中被发现的兔子，猎物太容易溜走。#!#!\\n\\n大多数时候，人们要么因害怕失手而立即出手，要么悄无声息地尾随，指望能收获不止一个猎物。尽管他们最终都会将我引向同样的结局，但我发现自己正处于同样的境地。\\n\\n我最近得知，[scheme_agent.GetName]是这帮自称「藏匿于沼泽者」的穷凶极恶的激进分子中的一员——他们一边在纳哈辛各地从事破坏活动，一边宣称在为解放纳哈辛而战。如今时间飞速流逝，我必须赶在[scheme_agent.GetSheHe]得知我已知情之前迅速行动。我可以立刻抓住[scheme_agent.GetHerHim]开始审讯——甚至严刑拷打，榨取[scheme_agent.GetSheHe]所知的一切；也可以悄然尾随，找到他们的集会之处，指望在那里将他们一网打尽。\\n\\n#N 无论如何，选择权在我。#!",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4156.a_c_tt":
        "你找到了「藏匿于沼泽者」的秘密巢穴。",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4158.a_tt":
        "#N 随着「藏匿于沼泽者」被铲除，你距离粉碎西里亚尼人又近了一步，并能在达尔战争爆发时阻止一场起义。#!",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4159.a_tt":
        "#N 随着「藏匿于沼泽者」被铲除，你距离粉碎西里亚尼人又近了一步，并能在达尔战争爆发时阻止一场起义。#!",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4160.desc":
        "奇怪。\\n\\n我的信本应早就收到答复，但我依然一无所获，没有回音可供咀嚼。我在房间里来回踱步，脑海中浮现出上百种猜测。\\n\\n然后，我得出了那个我的理智拒绝接受无数次的结论。\\n\\n#N 「藏匿于沼泽者再也藏不住了。」#!\\n\\n无论发生了什么，多亏[nahashin.GetName]的慷慨，我很快就会知晓，但有一件事已经明了。",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4162.desc":
        "尽管[GetTitleByKey('c_val_royeaux').GetBaseNameNoTier]不愿看到，沼泽如今自由了。纳哈辛已脱离奥莱的统治，如今由自己人治理，头上再没有宗主。而最终极的证据，就是眼前书桌上的这封信。\\n\\n这封信第一次以通用的[GetGlobalVariable('orlesian_culture_var').Culture.GetName]写成，而非古老的[GetGlobalVariable('ciriane_culture_var').Culture.GetName]，或许是存心要羞辱我们，信的内容如下：\\n\\n#italic「藏匿于沼泽者最后一次向您致敬，[GetPlayer.GetFirstName]。纳哈辛如今自由了，因此我们与您的纷争就此结束。我们将解散，因为我们的目标已经达成，从此再不会折磨您。\\n\\n愿您善治您的人民，因为我们将在沼泽的这个新时代里，引导他们远离奥莱。」#!",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4162.a":
        "「叹服完美吧，因为它转瞬即逝」，密谋者。",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4163.desc":
        "尽管[GetTitleByKey('c_val_royeaux').GetBaseNameNoTier]不愿看到，沼泽如今自由了。纳哈辛已脱离奥莱的统治，如今由我们自主治理，头上再没有宗主来指手画脚——穿什么、向谁纳税、为谁而死。\\n\\n没有什么比书桌上这封信更能证明这一成就。\\n\\n#italic「致藏匿于沼泽者：\\n\\n我最后一次以这样的方式写信给你们，因为我们的目标已经达成，如今我们可以自治，无需再听命于瓦勒罗奥的号令。感谢索米萨里安，我们胜利了。既然我们已经解散，你们愿意回归我们旧日的信仰吗？」#!",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4260.desc":
        "自反抗奥莱的叛乱以来，我们马雷斯乔瓦人已走了这么远。我们夺回了自己的土地，重拾了自己的信仰，更锻造出一个足以挑战[GetTitleByKey('c_val_royeaux').GetBaseNameNoTier]的帝国——一个足以傲然屹立于安德拉丝特教圣座面前的帝国。\\n\\n然而我从未料到会发生这样的事。\\n\\n今天，一名名叫[ciriane.GetFirstName]的男子来到我的宫廷，向我提出一个独一无二的提议。他代表所有在我这片土地上行迹无踪的部落提议，要我加入他们的古老之道。我和我的家族一次又一次地证明，我们为纳哈辛和[GetGlobalVariable('ciriane_culture_var').Culture.GetName]而战，我们拥护索米萨里安。正因如此，他们如今提议让我成为他们中的一员，向世界展示他们竭尽全力保留下来的文化。\\n\\n[mareschois.GetFirstName]反对道：#italic「接受西里亚尼部落之道，无异于背弃你为马雷斯乔瓦人缔造的未来！你将加入那些部落——诚然，是他们向我们展示了古老的信仰。但我们已经超越了他们的方式！我们已经超越了那被他们如此珍视、永远不愿放手的过去！我们无需再听从他们的话语，因为我们能证明，我们可以书写一段传奇的故事——不是依附于西里亚尼人的故事，而是人们愿意追随自身的故事！」#!",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4262.desc":
        "接受提议后，我立刻被带入纳哈辛最深处，在[mareschois.GetFirstName]不悦的目光下，与部落同住——哪怕只有几天。\\n\\n那些日子里，我在所有事务上都受到考验，一刻也不得歇息。历史、古老的治理之道，还有风俗与失传已久的战法……连睡眠都不安稳，因为我躺在床上时，他们仍有东西要教我。\\n\\n然而，当一切结束时，我坐在久别重逢的旧部落酋长们面前——这是多年来他们头一次齐聚一堂——我将他们教给我的一切尽数道来。他们治理的方式、言谈与相处之道，我全部说出，展示我所能展示的，解释我所知晓的。\\n\\n最后，一名酋长在帐篷中站起身来，说道：#italic「我们认定，你已知道一切该知道的。我们宣布你为我们的一员，因为你已证明对这片土地的忠诚，并向我们展示了你对文化的理解。我们中的一些人将走出阴影追随你，但要记住，我们的一些部落会将你新信仰的成员视为兄弟，而非他们的一份子。现在去吧，因为你是西里亚尼中的天选者，你将把西里亚尼带回光明之中，那是他们本应身处之地。#!",
    "DATAW/DATAW_events/DATAW_ciriane_rebellion_events_l_english.yml||dataw_ciriane_rebellion.4265.desc":
        "过去几周，关于[high_dev_county.GetName]的示威乃至斗殴的传闻，不断传入我的宫廷。\\n\\n最后，一名神情窘迫的官员送来一份报告，详细说明当地部落一直在抱怨，他们的传统土地因新的#italic「工程」#!遭到破坏，他们认为这些工程纯属浪费时间和资源。\\n\\n我强忍住叹息，当地劳工一直无法满足他们的要求，于是把这桩麻烦捅到了我这里。\\n\\n若我迟迟不处理，天知道事态会恶化到什么程度，平息这些怨言需要果断的行动。",

    # ---------------- DATAW_dalish_blood_ritual_events (6) ----------------
    "DATAW/DATAW_events/DATAW_dalish_blood_ritual_events_l_english.yml||DATAW_dalish_blood_ritual_events.1.desc":
        "近来宫廷里的日子令人难以忍受，战局糟糕透顶，许多贵族已经开始直面一个事实：我们或许正在经历祖先们很久以前在阿尔拉森经历过的一切。我们眼下节节败退，人们开始考虑孤注一掷的办法。\\n\\n当我看到又一位贵族抱怨战争对他领地庄稼的影响时，我看到四名精灵结伴走来，周身带着一种源自我们所有人心中那股挥之不去的绝望的自信。\\n\\n「您好，我的君主！」第一个走进来的人高声道，「我是[ritual_cillian.GetFirstName]，这几位是我的同伴[ritual_hedolen.GetFirstName]、[ritual_bellara.GetFirstName]和[ritual_amylia.GetFirstName]。我们都是声名显赫的[Concept('mage','Mages')|E]，并对战争的局势深感忧虑。不过，我知道如何扭转乾坤。」\\n\\n当宫廷安静下来聆听他的提议时，西利安重拾自信，继续说道。「我知道一种仪式，需要用到[sulevin_blade.GetName]，它可以帮助我们荣耀的魔法贵族对抗[shem|E]大军。您和少数被选中的人将能以更小的代价施放法术，并持续获得关于战略与战斗之道的宝贵洞见。」\\n\\n当人群在我周围议论纷纷、争论不休时，我思忖着那个迄今尚未言明的关键点——这场仪式的代价。因为人人都知道，一场以更小代价施法的仪式意味着需要献祭，而那些「洞见」可能源自极其危险的来历。聆听恶魔、沉溺于血魔法，难道真的是拯救达尔的唯一途径吗？为了拯救另一个家园，而变成摧毁我们故土的那种存在，值得吗？\\n\\n「现在，我们只恳求您的支持与参与，我荣耀的君主。」",
    "DATAW/DATAW_events/DATAW_dalish_blood_ritual_events_l_english.yml||DATAW_dalish_blood_ritual_events.2.desc":
        "当被告知损失的程度时，我只能惊恐地看着一切。看来[ritual_cillian.GetFirstName]和他的同谋者们没能带走[sulevin_blade.GetName]。数十名翡翠骑士如今已死，或被烧焦、被冰冻，或更惨——全都出自[ritual_bellara.GetName]和她老师之手。\\n\\n我被告知，[sulevin_blade_owner.GetTitledFirstName]侥幸生还，代价是一条被冻伤、不幸无法保全的腿。显然，在这位可怜的逃生者逃离时，只听到贝拉拉带着病态的笑容，回应一名苦苦哀求的年轻士兵时说的一句话。\\n\\n「如果教会把我们当成怪物，那我们又何必争辩？」",
    "DATAW/DATAW_events/DATAW_dalish_blood_ritual_events_l_english.yml||DATAW_dalish_blood_ritual_events.4.desc":
        "「[ROOT.Char.GetFullName]！你因涉嫌参与血魔法仪式而被捕！」\\n\\n这句话令我措手不及，我转过身，看到一名[fade_hunter|E]——翡翠骑士中专事追猎血法师与恶魔的分队——在我面前拔出了剑。毫无疑问，他出现在这里，是因为我在宫廷中当众接受了[ritual_cillian.GetFirstName]的提议。\\n\\n「您或许是达尔的统治者，我们或许正处在危机之中，但这不会阻止我捍卫统治我们王国的律法，阻止这场污秽的行径！您有一刻时间为自己辩解，否则您将被收押，如有必要，将动用武力！」",
    "DATAW/DATAW_events/DATAW_dalish_blood_ritual_events_l_english.yml||DATAW_dalish_blood_ritual_events.5.desc":
        "「仪式的时候到了。」\\n\\n这句话出自[ritual_cillian.GetFirstNamePossessive]的使者[ritual_amylia.GetFirstName]之口，简短而凝练。然而这六个字却回荡着多重情绪。\\n\\n狂热、骄傲、绝望，以及对未来的恐惧。仇恨与激进主义，混杂着对失去第二家园的恐惧，以及对必须为守护它而付出的代价的恐惧。信中更详细地说明了仪式将如何进行。四名被俘的人类士兵将被带往南方，进入古木荒野中一座曾经神圣的神庙，那里的帷幕稀薄。\\n\\n时机已到，事到如今我已无法拒绝这份邀约，因为我已深陷其中，而达尔本身正处于存亡关头。",
    "DATAW/DATAW_events/DATAW_dalish_blood_ritual_events_l_english.yml||DATAW_dalish_blood_ritual_events.11.desc.mage":
        "祭品的鲜血洒落在我们脚下的地面。精魂与恶魔向我们逼近，[ritual_cillian.GetFirstName]不知疲倦地与幽界的居民讨价还价。最终，人类的血已开始干涸，就在这时，我突然感到脑中一阵刺痛。我闭上眼睛，双手抱头承受着这剧烈的疼痛——所幸只持续了一瞬——然后重新睁开眼睛。\\n\\n#italic 美极了。\\n#!\\n我能看到精魂的残影穿行于神庙之中，还有无处不在的绿色裂隙与云雾，仿佛占据了整个空间，漂浮在空中，像幽界本身一样不真实。若我凝神，无论看向何处，都能看到一团永不停歇的精魂、废墟与云雾，它似乎会随着我的心意微微改变形态。\\n\\n#italic 这就是帷幕吗？\\n#!\\n接下来的几分钟里，我的双眼逐渐失去了那种与魔法之真实相连的感知，但我仍能感到幽界在我体内、在我四周，以及从中汲取力量是多么容易。西利安走近我，开口道。\\n\\n「您现在感受到的，大人，正是我仪式的成果。如果骄傲值得信任，我们现在与幽界的联系比以往任何时候都更紧密，哪怕只是暂时的。从中汲取力量将更加容易，毫无疑问这将帮助我们赢得战争。」\\n\\n当然，最严重的后果没有说出口。一旦效果消退，我与幽界的联系将永久减弱，正如所有施行血魔法之人——尤其是这种规模的血魔法——都会遭遇的那样。\\n\\n西利安随后取出[sulevin_blade.GetName]，面带微笑，将它递到我手中。若非形状，这柄剑几乎令人认不出来，因为它触手温热。\\n\\n「幽界还赐予我们一柄比以往更强大的剑。苏勒文之刃变得更加锋利、更加致命，充满嗜血与愤怒。我不知道是否有一缕愤怒恶魔如今栖身于剑中，也不知道那是否可能，但感觉就是这样。从今往后，苏勒文之刃将成为[blade_of_vengeance.GetName]。」",
    "DATAW/DATAW_events/DATAW_dalish_blood_ritual_events_l_english.yml||DATAW_dalish_blood_ritual_events.12.desc.intro":
        "自从坐上[ROOT.Char.GetTitleAsName]之位以来，我注意到种种奇异之事。前任书桌上关于一种奇异仪式的笔记、四名法师谈论「苏勒文摇篮」的信件，还有关于各种仆从的流言，说[dalish_blood_ritual_instigator.GetTitledFirstName]一直在钻研血魔法。\\n\\n",

    # ---------------- DATAW_filler_events (4) ----------------
    "DATAW/DATAW_events/DATAW_filler_events_l_english.yml||DATAW_events_brecilian_forest.0001.tit":
        "迁入[title.GetBaseNameNoTier]",
    "DATAW/DATAW_events/DATAW_filler_events_l_english.yml||DATAW_events_brecilian_forest.0001.desc":
        "随着我们最近征服[title.GetBaseName]，许多[elvhen|E]开始迁入布雷西利安森林，视之为我们人民的新家园。\\n\\n#!然而，随着这批难民涌入定居，与当地[title.GetProvince.GetCulture.GetCollectiveNoun]的冲突也随之而来。他们声称自己早已在此定居了更久，精灵无权将他们逐出世代相传的家园。由于没有本地统治者来维护他们的土地权利，当地[title.GetProvince.GetCulture.GetCollectiveNounNoTooltip]在精灵手中遭到驱逐之事无疑将继续畅通无阻地进行下去，把当地人赶出这片土地，赶进一个他们一无所知的世界。\\n\\n#!此外，森林中的许多人对[title.GetBaseNameNoTooltip]的局势忧心忡忡，因为可以预见，若我们接管另一片地区，类似的情形也将重演。",
    "DATAW/DATAW_events/DATAW_filler_events_l_english.yml||DATAW_events_brecilian_forest.0001.opt.a":
        "这不会赢得当地人的好感。",
    "DATAW/DATAW_events/DATAW_filler_events_l_english.yml||DATAW_events_brecilian_forest.0001.opt.a.tt":
        "达利许人视布雷西利安森林为一个可以称之为家的新家园。\\n\\n#!因此，该地区每征服一个伯爵领，都将获得[GetModifier('brecilian_elvhen_culture_automatic_modifier').GetNameWithTooltip][modifier|E]，持续 20 年。\\n\\n#!若人类直接接管该伯爵领，[GetModifier('brecilian_elvhen_culture_automatic_modifier').GetNameWithTooltip]将停止，当地人也会确保此类事情不再发生。",

    # ---------------- DATAW_hassandriel_events (9) ----------------
    "DATAW/DATAW_events/DATAW_hassandriel_events_l_english.yml||FenHarelVarGhilana_GLOSS":
        "「恐狼指引我们」，一句常见的精灵谚语，暗示事情正朝最坏的方向发展。",
    "DATAW/DATAW_events/DATAW_hassandriel_events_l_english.yml||Virenasalin_GLOSS":
        "一句精灵战吼，意为「我们必胜」。",
    "DATAW/DATAW_events/DATAW_hassandriel_events_l_english.yml||VirGhilasvirbanal_GLOSS":
        "精灵语：「我们将去往之处，可怕至极。」",
    "DATAW/DATAW_events/DATAW_hassandriel_events_l_english.yml||Melanaenathimlasenaste_GLOSS":
        "精灵语：「愿谦卑带来眷顾」。一句谚语，暗示保持谦卑才是正确的行事之道。",
    "DATAW/DATAW_events/DATAW_hassandriel_events_l_english.yml||irvirghilana_GLOSS":
        "一句精灵语，大意是「我将指引我们」。",
    "DATAW/DATAW_events/DATAW_hassandriel_events_l_english.yml||Iremahlashalharrelan_GLOSS":
        "精灵语：「我要杀了你，叛徒！」",
    "DATAW/DATAW_events/DATAW_hassandriel_events_l_english.yml||Mabanallashalamshirvarvhen_GLOSS":
        "精灵语：「你对我们的人民毫无助益。」",
    "DATAW/DATAW_events/DATAW_hassandriel_events_l_english.yml||Emmasolashimvardinan_GLOSS":
        "精灵语：「傲慢铸就了我们的末日。」",
    "DATAW/DATAW_events/DATAW_hassandriel_events_l_english.yml||MaGhilanamirdinan_GLOSS":
        "精灵语：「引我步入死亡」。这句话常为那些不再渴望活下去的人所用，祈求世界引领他们投入死亡甜蜜的怀抱。",

    # ---------------- DATAW_jader_flavour_events (1) ----------------
    "DATAW/DATAW_events/DATAW_jader_flavour_events_l_english.yml||DATAW_jader_flavour_travel.0002.desc":
        "一件奇怪的东西，我们发现它被冲上了岸。\\n\\n当我们只是从[raider.GetCurrentLocation.GetName]的海岸附近经过时，我们似乎发现了船只残骸。毫无疑问，这是一艘雅德船，至于是否有幸存者，那就只有天知道了。\\n\\n#bold「救命！来人啊救命！」#!\\n\\n当我们听到船上传来的呼喊声时，我们飞奔着去营救我们自己人中的一员。然而，我的同伴[random_entourage_member.GetName]指出，那人的口音并非[GetTitleByKey('k_jader').GetBaseNameNoTier]的口音，尽管船是那里的。\\n\\n当我们赶到呼喊声的源头时，我同伴的怀疑得到了证实。我们面前是一个[raider.GetWomanMan]，他身上的伤疤和声音都昭示着[raider.GetHerHis]真正的来历。他用觉醒之海掠夺者那混杂了塞达斯各地腔调的古怪语言说道，[raider.GetSheHe]向我们呼救。\\n\\n「你们好，尊贵的旅人们！我是[raider.GetName]，一名来自[GetTitleByKey('k_jader').GetBaseNameNoTier]的卑微商人，在这片土地上搁浅了。我想请你们帮忙搬动这根沉重的圆木，因为我的腿被压在下面了。」\\n\\n[raider.GetHerHis]模仿我族人腔调的努力实在拙劣，但很明显，这更多是出于绝望与恐惧，而非真正的恶意。如果我帮助这名海盗，金子显然已经摆上了台面，但[raider.GetSheHe]真的值得我帮助吗？毕竟她很可能从我的人手中偷了一艘船。",

    # ---------------- DATAW_major_decisions_events (22) ----------------
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||DATAW_major_decision.00051.desc":
        "如今布雷西利安人已在一位米格瑟恩的领导下团结起来，我的封臣们开始向我寻求指引，因为这是我们的人民有史以来第一次以这样的方式团结一致。\\n\\n当然，我的人民渴望对森林进行更坚固的设防，以抵御觊觎我们家园的外来者。\\n\\n但是，我的一名朝臣，一位名叫[brucilian_scholar.GetNameNoTooltip]的[brucilian_scholar.GetWomanMan]，找到我，呼吁采取另一种方式。\\n\\n「我们的人民与世隔绝，」[brucilian_scholar.GetSheHe]说道，「我们很强，没错，但我们孤立无援，而每过一年，世上就会出现一项传不到我们这里的发明，让我们愈发落后。」\\n\\n「我理解我们的人民要求不被外人打扰，但从长远来看，这种态度会签下我们的死亡令。如果我们希望人民生存下去，避免那些耳朵如刀锋般尖锐之人的命运降临到我们头上，我们就必须向世界敞开自己。」",
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||gwaren_integration_road_tooltip":
        "[GetGeographicalRegion('world_ferelden_brecilian_forest').GetName]中的伯爵领永久获得[GetModifier('gwaren_safe_passage_modifier').GetNameWithTooltip][modifier|E]。",
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||gwaren_integration_resistance_tooltip":
        "[GetGeographicalRegion('world_ferelden_brecilian_forest').GetName]中任何为[GetCulturePillar('heritage_elvhen').GetName]或布雷西利安文化的伯爵领，都将获得[GetModifier('brecilian_barbarian_resistance_modifier').GetNameWithTooltip][modifier|E]，持续 20 年",
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||DATAW_major_decision.0012.custom":
        "[GetGeographicalRegion('world_ferelden_brecilian_forest').GetName]中的所有[counties|E]",
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||DATAW_elvhen_convert_or_hybridize_tt":
        "你将在伯爵领皈依修正与[cultural_acceptance|E]之间做出选择",
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||DATAW_major_decision.0012.tit":
        "新家园，旧居民",
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||DATAW_major_decision.0012.start.desc":
        "我们已牢牢掌握[GetTitleByKey('k_brecilian_forest').GetBaseNameNoTier]。更妙的是，我们驱逐了所有曾在这片令我们如此追忆阿尔拉森的土地上掌权的人类统治者。如今，精灵是这片土地唯一的主人。",
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||DATAW_major_decision.0012.brecilians.desc":
        "\\n\\n#!尽管我们或许是唯一的主人，却并非唯一的居民。许多人类先于我们居住在这片土地上。他们自称[GetCultureByKey('brecilian').GetCollectiveNoun]，对外人戒心重重，如同他们的「森林女士」一样崇拜精魂。\\n\\n#!为了使布雷西利安森林成为我们真正的家园，我们必须以某种方式与旧居民做个了断。",
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||DATAW_major_decision.0012.no_brecilians.desc":
        "\\n\\n#!尽管我们或许是唯一的主人，我们却并非它唯一的居民。许多人类先于我们居住在这片土地上；他们的名字很快将被时间遗忘。\\n\\n#!为了使布雷西利安森林成为我们真正的家园，我们必须组织好对该地区的定居，正如长征结束时达尔得以定居一样。",
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||DATAW_major_decision.0012.opt.a":
        "#italic [Glossary('Andaran atish'an, Falon','andaran_atishan_falon_GLOSS')]。",
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||DATAW_major_decision.0012.opt.b":
        "若他们能看见我们之间的相似之处，或许我们可以共存。",
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||DATAW_major_decision.0012.b.custom":
        "所有带有[GetModifier('brecilian_elvhen_culture_automatic_modifier').GetNameWithTooltip][modifier|E]的[counties|E]",
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||andaran_atishan_falon_GLOSS":
        "「朋友，请平安进入此地。」——精灵语。",
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||DATAW_elvhen_co_existance_path_brecilian":
        "这将使你走上与布雷西利安人共存之路",
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||DATAW_major_decision.0013.tit":
        "第三家园",
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||DATAW_major_decision.0013.desc":
        "世世代代的[elvhen|E]都听着长征的故事长大。那场穿越半个塞达斯的缓慢而艰险的跋涉，有太多人死去，太多人被帝国重新锁上镣铐带回。如此多的人听着这些关于坚忍的故事长大，听着[GetTitleByKey('k_the_dales').GetBaseNameNoTier]——我们的第二家园——如何建立的故事长大。\\n\\n#!也许有一天，人们也会以这样的崇敬谈论我的功业。但眼下，我们欢庆。无论谁挡在我们的路上，我们都已辛勤耕耘、浴血奋战，在这片土地立足。在这片土壤上，我们缔造了第三家园。",
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||DATAW_major_decision.0013.opt.a":
        "为缔造这片土地的荣光！",
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||DATAW_major_decision.0013.opt.b":
        "或许我们可以更进一步效仿达尔。",
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||DATAW_major_decision.0013.opt.b.custom":
        "[GetGeographicalRegion('world_ferelden_brecilian_forest').GetName]中所有文化为[GetCulturePillar('heritage_elvhen').GetName][heritage|E]的[counties|E]，有 25% 的几率随你皈依",
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||DATAW_major_decision.0010.tit":
        "帝国的荣光",
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||DATAW_major_decision.0010.desc":
        "对费罗登谷地的征服已经完成。科迪勒斯一世驾崩后，安德费尔斯与西部自由行省脱离了帝国。许多人说奥莱已达鼎盛，我们再也不可能达到那样的伟大。\\n\\n如今，我们用事实证明了他们的错误。我们夺取了我们挚爱的先知安德拉丝特的故土。如今每位朝圣者都能安全地前往费罗登，帝国大军无处不在，保障着犬领们从未能保障的安全。\\n\\n今天，奥莱荣耀归来，正如它注定如此。这是成为塞达斯最伟大帝国的第一步——比特文特帝国曾有过的辉煌更加伟大。",
    "DATAW/DATAW_events/DATAW_major_decisions_events_l_english.yml||DATAW_major_decision.0010.opt.a":
        "[andraste|E]万岁！奥莱万岁！",

    # ---------------- DATAW_sack_of_val_royeaux_events (3) ----------------
    "DATAW/DATAW_events/DATAW_sack_of_val_royeaux_events_l_english.yml||DATAW_sack_of_val_royeaux_events.0003.desc":
        "城市持续燃烧、走向毁灭之际，我听到远处传来哭喊声。一名[orlesian_courtier.GetWomanMan]的哭喊，被许多其他人围着。当我转过街角，看到喊声的源头时，我看见一名帝国朝臣被我们的士兵团团围住。\\n\\n「求求你们！」[orlesian_courtier.GetSheHe]喊道。\\n\\n「我是[orlesian_courtier.GetName]，我对你们没有恶意！我只想拯救[epic.GetName]免遭毁灭！它是一件价值连城的文物，无疑[ROOT.Char.GetCulture.GetName]人懂得历史的价值！」",
    "DATAW/DATAW_events/DATAW_sack_of_val_royeaux_events_l_english.yml||DATAW_sack_of_val_royeaux_events.0004.desc":
        "月亮已高悬天际，洗劫毫无停歇的迹象，我的士兵们开始向城里最神圣的地方之一推进：受膏者皇帝[kordillus_i.GetFirstName]之墓——奥莱与奥莱教会的奠基者。\\n\\n当我跟随他们走进陵墓被撞破的大门时，我看到[random_dalish_knight_2.GetFirstName]高举着剑，贪婪地打量着墓中的珍宝。在精心建造的房间中央，我可以看到盛放[ashes.GetName]的骨灰瓮，旁边基座上放着[emperor_shield.GetName]，以及[scepter.GetName]和[anointed_armor.GetName]——全都是这位前皇帝的遗物。\\n\\n我看到我骑士的剑高高举起，即将劈向受膏者的骨灰，我明白，若我不出手干预，这位历史性人物之墓将遭受何等程度的毁坏。",
    "DATAW/DATAW_events/DATAW_sack_of_val_royeaux_events_l_english.yml||DATAW_sack_of_val_royeaux_events.0005.desc":
        "自洗劫开始已过去数小时，随着秩序在军队中慢慢恢复，烈焰已席卷全城，带来更多的毁灭。当太阳升起、大火终于熄灭时，我眼前是一片彻底的荒芜景象，任何言语都不足以形容。\\n\\n城里许多居民早已逃往乡间，传播着关于瓦勒罗奥屠夫及其恶魔军团的故事。",

    # ---------------- DATAW_sack_of_val_royeaux_orlais_events (1) ----------------
    "DATAW/DATAW_events/DATAW_sack_of_val_royeaux_orlais_events_l_english.yml||DATAW_sovr_events.0007.dalish_chantry":
        "在远处，我听到一个报信人在高喊。那是警报之声，向平民与贵族一同唱响。远处传来信使的叫喊。\\n\\n「[chantry|EU]来抓我们了！[Concept('shemlen','Shemlens')|E]要来屠杀我们和我们的文化，就像帝国当年那样！」\\n\\n我再也听不清消息的其余部分，愤怒与痛苦同时淹没了我，盖过了所有其他声响。怎么会走到这一步？达尔有这么多人——包括我自己——接受了造物主的圣言，全都是为了避免这样的结局。我们教会的创立将王国推到了崩溃的边缘，可这依然不够。为什么我们信仰造物主还不够？\\n\\n我绞尽脑汁想着教会想要毁灭我们的一切理由。他们是想要我们的土地？仅仅是因为我们与他们不同？无论他们的理由是什么，如今都清楚明了：我们之间的紧张关系从来都与信仰无关。我们还以为与之有关，真是愚蠢。但现在不是悔恨的时候。现在是保护我们第二家园的时候，无论付出什么代价。",

    # ---------------- DATAW_ulstor_events (1) ----------------
    "DATAW/DATAW_events/DATAW_ulstor_events_l_english.yml||western_provinces_become_avvar":
        "你领地的西部行省将由阿瓦尔战士定居",

    # ---------------- da_startup_events (10) ----------------
    "DATAW/DATAW_events/da_startup_events_l_english.yml||startup.0004.d":
        "我们发现一名形单影只的幸存者，在[GetTitleByKey('k_the_dales').GetBaseNameNoTier]游荡。他的手指扭曲而布满伤疤，皮肤伤痕累累，仿佛被极寒冻伤。临终前，他恳求我们不要再深入，胡言乱语地说着一个苍白的[demon|E]，带来了寒冷与死亡。\\n\\n在他语无伦次的呓语中，他一遍又一遍地重复着这首诗。\\n\\n#italic「我是乌鸦：战场上的名号\\n我是风：在夜里哭泣\\n我是剑：渴望鲜血\\n我是冰：凛然冻结\\n我是那声音，除我之外\\n谁又在风暴中被听见」\\n#!\\n我是怒火：每一次失去的怒火",
    "DATAW/DATAW_events/da_startup_events_l_english.yml||startup.0005.d":
        "#italic「且听这开端，这黎明与肇始\\n#italic 无畏的乌尔斯托，性情粗犷而鲁莽。\\n#italic 战阵中风雨飘摇，血怒蒙蔽了智慧。\\n#italic 年轻未历练，初掌权柄而来，\\n#italic 待友热忱，却因骄傲而善变\\n#italic 他率领族人，唤来狼的名号，追寻\\n#italic 危险的召唤，血脉中悸动的颤音。\\n#italic 前往[GetTitleByKey('b_edgehall').GetBaseNameNoTier]，矮人铸就的坚固要塞，\\n#italic 群山环抱，酋长崭新的堡垒。」\\n#italic ——《狼手传奇》",
    "DATAW/DATAW_events/da_startup_events_l_english.yml||Eluvian_GLOSS":
        "一面用途神秘的上古精灵镜。",
    "DATAW/DATAW_events/da_startup_events_l_english.yml||startup.0014.d":
        "#italic 我穿过漫天灰烬中的阳光，感到温暖\\n谁来指引我们走入黑夜？\\n业已开始的，是那将迫使分裂的战争\\n将要到来的，是烈焰与时间的终结\\n —— 出自歌曲「我就是那位」，译自精灵语原文 \\n\\n#!我原本希望，既然这是件小事，便能和平解决。当我抵达时，局势已经剑拔弩张。据我的人报告，一小队猎人穿过森林追逐一头母鹿，却遭遇了一群达利许氏族成员，弓弩刀剑相向。按照[elves|E]的说法，是我的人在追猎这头母鹿时侵入了他们的土地，破坏了我们在不久前才艰难建立的脆弱和平。\\n\\n争吵声越来越高，混乱之中，双方聚集了越来越多的人，火上浇油。起初只是两支小小狩猎队之间的争执，如今已发展到每边十到十五人。即便[kordillus_ii.GetName]亲自以我的名誉相问，我也无法确定是哪一方先动的手。可惜——今天本不必失去那么多生命。\\n\\n紧张局势持续升温。我看得出，这场战争在好转之前只会愈演愈烈。我一定能说些什么，让他们明白道理。",
    "DATAW/DATAW_events/da_startup_events_l_english.yml||startup.0018.t":
        "行进的流亡者",
    "DATAW/DATAW_events/da_startup_events_l_english.yml||startup.0018.d":
        "曾几何时，我与赫尔西尼亚的贵族们比邻而居。我漫步在那些法师领主曾前往静养的古老宫殿旁。没有人敢与我作对，因为人人都畏惧我的财富。\\n\\n然而我当时年轻而愚蠢。我被打败，从我称之为家的城市中逐出，像乞丐一样无助。但我不能就此垮掉。我不能就此躺下等死。\\n\\n于是，我创建了这个佣兵团——阿克冯之刃——率领它穿越自由行省，历经无数战斗。这二十年艰辛岁月，如今我发觉自己在异乡渐渐老去，思考着将留下些什么。",
    "DATAW/DATAW_events/da_startup_events_l_english.yml||startup.0018.a":
        "在这里，他们会给予我应得的尊重。",
    "DATAW/DATAW_events/da_startup_events_l_english.yml||startup.0019.t":
        "达尔之灾",
    "DATAW/DATAW_events/da_startup_events_l_english.yml||startup.0019.d":
        "'#italic 于是，在黎明前的数小时里，达默特斯王诅咒了造物主之名。\\n他向那恶魔焚烧祭品，赞美她\\n以求他的土地得以幸免。' \\n\\n#! ——《哀歌》6:22 \\n\\n那些尖耳朵也好不到哪去。他们背弃了真神，拥抱起虚假的偶像，正如当年的达默特斯。当他们背弃[maker|E]、带领我们愈发远离他光荣的归来时，他们唾弃了同胞中最伟大者——沙坦。他们接受我们赠予的达尔，然后袖手旁观，看着蒙西马尔化为灰烬。\\n\\n我的残忍并非出于一己私欲，而是出于彻底的虔诚。必须有人代造物主行使神圣的报应。每一名精灵都对这场背叛负有责任。我们曾给他们机会，让他们成为我们光荣圣咏的一部分。如今，他们该付出代价了。",
    "DATAW/DATAW_events/da_startup_events_l_english.yml||startup.0019.a":
        "他们在此世与彼岸都休想安歇。",

    # ---------------- dataw_mage_court_enchanter_events (1) ----------------
    "DATAW/DATAW_events/dataw_mage_court_enchanter_events_l_english.yml||dataw_mage_court_enchanter_events.0001.c":
        "[mystic_option.GetFirstNameNoTooltip]自称受过「替代疗法」的训练。",

    # ---------------- DATAW_focuses (5) ----------------
    "DATAW/DATAW_focuses/DATAW_focuses_l_english.yml||magic_elemental_focus":
        "元素专注",
    # magic_elemental_focus_modifier: 纯 token -> SCRIPT_COPY
    "DATAW/DATAW_focuses/DATAW_focuses_l_english.yml||magic_elemental_focus_desc":
        "随心所欲地塑造元素。",
    "DATAW/DATAW_focuses/DATAW_focuses_l_english.yml||magic_elemental_focus_effect_desc":
        "专注于元素可获得：",
    "DATAW/DATAW_focuses/DATAW_focuses_l_english.yml||magic_practical_focus_desc.a":
        "魔法为人类而生，绝不应凌驾于人类之上。",

    # ---------------- DATAW_game_concepts (5) ----------------
    "DATAW/DATAW_game_concepts_l_english.yml||game_concept_apostate":
        "背教者",
    "DATAW/DATAW_game_concepts_l_english.yml||game_concept_apostate_desc":
        "背教者是逃避法师之[circle|E]的「非法法师」。他们拥有[GetTrait('apostate').GetName( GetNullCharacter )]特质，因为[dataw_magic|E]在他们的故土是非法的。视个人的信仰而定，他们可能面临处决、征召，或[rite_of_tranquility|E]。",
    "DATAW/DATAW_game_concepts_l_english.yml||game_concept_shem_desc":
        "[shemlen|E]的简称，是精灵用来形容[human|E]的贬义词。字面意思是「迅捷」。",
    "DATAW/DATAW_game_concepts_l_english.yml||game_concept_the_calling":
        "召唤",
    "DATAW/DATAW_game_concepts_l_english.yml||game_concept_the_calling_desc":
        "召唤（待补）",

    # ---------------- DATAW_declare_war (3) ----------------
    "DATAW/DATAW_interactions/DATAW_declare_war_l_english.yml||MAGIC_ACTIONS":
        "魔法行动",
    "DATAW/DATAW_interactions/DATAW_declare_war_l_english.yml||interaction_category_magic":
        "魔法互动",
    "DATAW/DATAW_interactions/DATAW_declare_war_l_english.yml||interaction_debug_dataw":
        "@dataw_icon! #D 调试: #BER DATAW#!#!",

    # ---------------- DATAW_event_modifiers (43) ----------------
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||chantry_approval":
        "教会认可",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||elven_sympathizer":
        "精灵同情者",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||dalish_sympathizer":
        "达利许同情者",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_heal_on_me":
        "对我施放治疗",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_rock_armor_on_me":
        "对我施放岩石铠甲",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_rejuvenate_on_me":
        "对我施放复苏",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_mass_heal_on_me":
        "对我施放群体治疗",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_barrier_on_me":
        "对我施放屏障",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_life_ward_on_me":
        "对我施放生命守御",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_walking_bomb_on_me":
        "对我施放行尸炸弹",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_chain_lightning_on_me":
        "对我施放连锁闪电",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_regeneration_on_me":
        "对我施放法师再生",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_weakness_on_me":
        "对我施放虚弱",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_frost_weapons_on_me":
        "对我施放霜寒兵器",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_mana_cleanse_on_me":
        "对我施放法力净化",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_mana_drain_on_me":
        "对我施放法力汲取",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_dispel_magic_on_me":
        "对我施放法术驱散",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_inferno_on_me":
        "对我施放炽炎",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_spell_wisp_on_me":
        "对我施放法术精魄",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_heroic_defense_on_me":
        "对我施放英勇守势",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_heroic_offense_on_me":
        "对我施放英勇攻势",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_flame_blast_on_me":
        "对我施放烈焰冲击",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_winters_grasp_on_me":
        "对我施放冬之握",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_stone_fist_on_me":
        "对我施放石拳",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_arcane_bolt_on_me":
        "对我施放奥术弹",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_crushing_prison_on_me":
        "对我施放碾碎囚笼",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_mind_blast_on_me":
        "对我施放意志冲击",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_lightning_shock_on_me":
        "对我施放闪电冲击",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||cast_haste_on_me":
        "对我施放疾速",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||gwaren_trade_influx_county_modifier":
        "商贾涌入",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||gwaren_trade_influx_county_modifier_desc":
        "随着通往格瓦伦的更安全通道的故事传开，城镇迎来了商贾涌入，在数十年的艰难之后带来了备受欢迎的繁荣。",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||gwaren_safe_passage_modifier":
        "安全通道",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||gwaren_safe_passage_modifier_desc":
        "随着外国势力征服布雷西利安通道，大量工作得以开展，使这条昔日艰险的路径可以安全通行。",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||brecilian_barbarian_resistance_modifier":
        "蛮族抵抗",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||brecilian_barbarian_resistance_modifier_desc":
        "尽管许多人如今认为布雷西利安森林已被驯服、成为格瓦伦的一部分，当地人却视这一主张为完全不合法的，并一直不遗余力地骚扰任何被派来镇压他们的格瓦伦士兵。",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||brecilian_elvhen_culture_modifier":
        "达利许定居行动",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||brecilian_elvhen_culture_modifier_desc":
        "仅限[GetCulturePillar('heritage_elvhen').GetName]文化：[promote_culture|E]与[convert_county|E]速度：#P +75%#!",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||brecilian_elvhen_culture_automatic_modifier":
        "被迫流离",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||brecilian_elvhen_culture_automatic_modifier_desc":
        "近期的土地冲突导致许多布雷西利安人被精灵定居者赶出世代相传的家园。仅限[GetCulturePillar('heritage_elvhen').GetName]文化：[promote_culture|E]与[convert_county|E]速度：#P +50%#!",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||brecilian_elvhen_tall_county_modifier":
        "第三家园的诞生",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||brecilian_elvhen_dynasty_coexistance_modifier":
        "第三家园的奠基者",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||brecilian_elvhen_dynasty_settlement_modifier":
        "第三家园的奠基者",
    "DATAW/DATAW_modifiers/DATAW_event_modifiers_l_english.yml||is_apostate_opinion":
        "是一名[apostate|E]",

    # ---------------- DATAW_mottos (13) ----------------
    "DATAW/DATAW_mottos_l_english.yml||dynn_Muraillan_motto":
        "永恒燃烧，永恒屹立",
    "DATAW/DATAW_mottos_l_english.yml||dynn_Plalance_motto":
        "更近造物主",
    "DATAW/DATAW_mottos_l_english.yml||dynn_Charbon_motto":
        "根基深固",
    "DATAW/DATAW_mottos_l_english.yml||dynn_Macron_motto":
        "魅惑者与负心人",
    "DATAW/DATAW_mottos_l_english.yml||dynn_Hure_motto":
        "不屈之志",
    "DATAW/DATAW_mottos_l_english.yml||dynn_Bonchance_motto":
        "于黑暗中绽放光芒",
    "DATAW/DATAW_mottos_l_english.yml||dynn_Callier_motto":
        "自深渊崛起",
    "DATAW/DATAW_mottos_l_english.yml||dynn_Bolvin_motto":
        "纯净之翼，更纯之心",
    "DATAW/DATAW_mottos_l_english.yml||dynn_Marche_motto":
        "美丽的死亡",
    "DATAW/DATAW_mottos_l_english.yml||dynn_Ligon_motto":
        "感受我们的獠牙",
    "DATAW/DATAW_mottos_l_english.yml||dynn_Daloron_motto":
        "乘最黑的翼",
    "DATAW/DATAW_mottos_l_english.yml||dynn_Malecot_motto":
        "奥莱之最",
    "DATAW/DATAW_mottos_l_english.yml||dynn_Carrion_motto":
        "尽情享用盛宴",

    # ---------------- DATAW_nicknames (1) ----------------
    "DATAW/DATAW_nicknames_l_english.yml||nick_loyal_blade_of_orlais_desc":
        "[CHARACTER.GetShortUINameNoTooltipNoFormat|U]成功铲除了「藏匿于沼泽者」——一个实施了多起破坏行动的激进独立主义组织，从而证明[CharYourHerHimself(CHARACTER)]是奥莱最忠诚的仆人之一。",

    # ---------------- DATAW_religious_decision_events (1) ----------------
    "DATAW/DATAW_religious_decision_events_l_english.yml||DATAW_minor_decision.0702.desc.wilderness":
        "我走过古老的林地；神圣的枝叶沙沙作响，奏出任何乐器都无法比拟的乐音。\\n这里也很幽暗；树叶遮蔽了阳光，为这场景带来了恰如其分的阴翳。\\n在树下与树梢之间，我能听到风——或者，或许是幽灵与精魂，因为在这片地方，在这片林地中，死者长居于此。\\n我跟随德鲁伊们，他们低吟着、摇曳着，哀悼者紧随其后；德鲁伊们找到一棵树，施放咒语，除去霉菌，挖空树干的一部分。\\n树却不会死；我们每人走近树洞，说出最后的话语——一声告别，或许是一句诅咒——这属于哀悼者与死者，很快就轮到我了；要花上一会儿工夫，才能相信所发生的一切。\\n尽管我们一路走来一路歌唱，尽管我们花了数日涤净遗体上的罪愆与邪祟；我还是花了些时间，才决定该说些什么。\\n我说完之后，他们封上了树洞；他们又施放一个咒语，将遗骸封存于树中\\n「我们的同胞、我们的朋友、我们的爱人、我们的陌生人已然离去，[ROOT.Var('ancestor_to_bury').Char.GetSheHe]将长眠于此，在这片我们作为生者所弃绝、却在死亡时拥抱的树木与林木之间。」\\n我们随后离开；德鲁伊们不再低吟，风便刮了起来，森林重归黑暗，风的低语不再轻柔，它们愈发响亮，驱赶着我们离去；在我永远背过身之前，我深深吸了一口气，又叹息一声。",

    # ---------------- DATAW_traits (3) ----------------
    "DATAW/DATAW_traits_l_english.yml||trait_conscripted_mage":
        "征召法师",
    "DATAW/DATAW_traits_l_english.yml||trait_conscripted_mage_desc":
        "这名角色是一名依法被征召的法师，无论本人意愿如何，都被迫成为一名[knight|E]。他们是战争武器，仅此而已，再无其他。",
    "DATAW/DATAW_traits_l_english.yml||trait_conscripted_mage_character_desc":
        "[ROOT.GetCharacter.GetFirstNameNoTooltip]是一名依法被征召的法师，无论[ROOT.GetCharacter.GetSheHe]意愿如何，都被迫成为一名[knight|E]。[ROOT.GetCharacter.GetSheHe|U]是战争武器，仅此而已，再无其他。",
}

# 纯脚本键/格式串/空值: 值原样复制（键名全局唯一）
SCRIPT_COPY = [
    # buildings $var$ 引用
    "building_dustytop_fort_01", "building_dustytop_fort_01_desc",
    # court_positions 空值 / 格式串 / 纯 token
    "jank_magical_prowess_desc",
    "magical_prowess_value_breakdown_title", "magical_resistance_value_breakdown_title",
    "court_position_templar_trait", "court_position_tranquil_trait",
    "court_position_spell_wisp_modifier", "court_position_ancient_grudge_modifier",
    # focuses 纯 token
    "magic_elemental_focus_modifier",
]


def main():
    groups = {}
    for k in TR:
        rel, key = k.split("||", 1)
        groups.setdefault(rel, []).append(key)

    total_add, total_script, total_files = 0, 0, 0
    for rel in sorted(groups):
        en_path = os.path.join(EN_ROOT, rel)
        zh_rel = rel.replace("_l_english.yml", "_l_simp_chinese.yml")
        zh_path = os.path.join(ZH_ROOT, zh_rel)
        if not os.path.exists(en_path):
            print(f"[跳过] EN 不存在: {rel}"); continue
        if not os.path.exists(zh_path):
            print(f"[警告] ZH 不存在: {zh_rel}"); continue

        en, en_order, _ = read_map(en_path)
        zh, zh_order, zbom = read_map(zh_path)
        keys = set(groups[rel])

        lines, add, script = [], 0, 0
        for k in en_order:
            if k in keys:
                lines.append(f' {k}: "{TR[rel + "||" + k]}"')
                add += 1
            elif k in SCRIPT_COPY:
                lines.append(f' {k}: "{en[k]}"')
                script += 1
            elif k in zh:
                lines.append(f' {k}: "{zh[k]}"')
            else:
                print(f"  [警告] 无译文无存量: {rel}::{k}")
        stale = sorted(set(zh) - set(en))
        for k in stale:
            lines.append(f' {k}: "{zh[k]}"')

        lines.insert(0, 'l_simp_chinese:')  # CK3 本地化文件必须以语言头行开头
        out = ('\r\n'.join(lines) + '\r\n').encode('utf-8')
        out = (b'\xef\xbb\xbf' if zbom else b'') + out
        open(zh_path, 'wb').write(out)
        total_add += add; total_script += script; total_files += 1
        print(f"[{total_files}] {zh_rel}: 新增翻译={add} 脚本原样={script} 保留存量={len(en_order)-add-script} 保留旧键={len(stale)}")

    print(f"\n共 {total_files} 个文件, 新增翻译 {total_add}, 脚本原样 {total_script}")

    # 检查 TR 是否有未被使用的键（防止写错文件前缀）
    used = set()
    for rel in groups:
        for k in groups[rel]:
            used.add(rel + "||" + k)
    unused = set(TR) - used
    if unused:
        print("[警告] TR 中未使用键:", len(unused))
        for u in sorted(unused)[:10]:
            print("   ", u)


if __name__ == '__main__':
    main()
