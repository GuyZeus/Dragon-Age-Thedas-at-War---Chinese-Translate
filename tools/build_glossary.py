#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
构建 docs/glossary.json（术语表，跨文件统一用字的单一事实源）。
- names: 从 transliterate_names.py 的 OVERRIDES 导入（龙腾官方/通用中世纪名，~200 条）
- religion / culture / place / generic: 手工精选的 DA:TaW 概念/宗教/文化/地名/CK3 框架词
运行: python build_glossary.py
"""
import os, json, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import transliterate_names as T  # 复用 OVERRIDES

RELIGION = {
    "Maker": "造物主", "the Maker": "造物主", "Andraste": "安德拉丝特",
    "Andrastian": "安德拉丝特", "Chant of Light": "光明圣咏", "Chantry": "教会",
    "Exalted March": "崇高远征", "the Fade": "幽界", "Fade": "幽界", "the Void": "虚空",
    "Void": "虚空", "heresy": "异端", "heretic": "异端", "cult": "教派",
    "cult_of": "崇拜", "prophet": "先知", "adherent": "信徒", "devotee": "信徒",
    "priest": "神父", "priestess": "女祭司", "bishop": "主教", "chapel": "小教堂",
    "cathedral": "大教堂", "spirit": "精魂", "demon": "恶魔", "abomination": "亵物",
    "Circle of Magi": "法师之环", "Templar": "圣殿骑士", "the Black City": "黑城",
    "Golden City": "黄金城", "the Imperium": "帝国", "Magister": "法师领主",
    "Forgotten Ones": "遗忘者", "the Wilds": "荒野", "Andrastianism": "安德拉丝特教",
    "Old Gods": "远古之神", "the Old Gods": "远古之神", "Rite": "仪式",
    "doctrine": "教义", "tenet": "信条", "dogma": "教条", "faith": "信仰",
    "pantheon": "万神殿", "deity": "神祇", "god": "神", "goddess": "女神",
    "worship": "崇拜", "shrine": "神龛", "holy site": "圣地", "pilgrimage": "朝圣",
    "heaven": "天国", "paradise": "天国", "hell": "地狱", "sin": "罪",
    "Chasind": "查辛德", "the Chasind": "查辛德", "Avvar": "阿瓦尔", "the Avvar": "阿瓦尔",
    "Evanuris": "埃瓦努里", "the Evanuris": "埃瓦努里", "Elven": "精灵",
    "Qunari": "夸纳瑞", "the Qun": "昆道", "Tal-Vashoth": "塔尔瓦索斯",
    "saarebas": "萨瑞巴斯", "basra": "巴斯拉", "the Qunari": "夸纳瑞",
    "thedas": "塞达斯", "Thedas": "塞达斯", "Tevene": "特文特", "Teventer": "特文特",
    "Orlesian": "奥莱", "Fereldan": "费罗登", "Nevarran": "尼瓦兰",
    "Rivaini": "里瓦伊", "Antivan": "安提瓦", "Anderfels": "安德费尔斯",
    "the Free Marches": "自由边境", "the Korcari Wilds": "科卡里荒野",
    "the Dales": "戴尔斯", "the Anderfels": "安德费尔斯", "the Imperium": "帝国",
}

PLACE = {
    "Denerim": "德内里姆", "Amaranthine": "阿玛兰汀", "Val Royeaux": "瓦勒罗奥",
    "Redcliffe": "雷德克利夫", "Kirkwall": "柯克沃尔", "Ostagar": "奥斯特加",
    "Lothering": "洛瑟林", "Riverspring": "河泉", "Montsimmard": "蒙希马尔",
    "Churneau": "舒尔诺", "Jader": "雅德", "Serault": "塞罗",
    "Hossberg": "霍斯伯格", "Ansburg": "安斯堡", "Nevarra City": "尼瓦拉城",
    "Starkhaven": "斯塔克黑文", "Caerleon": "卡勒昂", "Wycome": "威科姆",
    "Vallenwood": "瓦伦伍德", "Arl Foreshadow": "阿领先兆", "Halamshiral": "哈拉姆希拉尔",
    "the Winter Palace": "冬宫", "the Grand Cathedral": "大教堂",
    "the White Spire": "白塔", "Kinloch Hold": "金洛克要塞", "Soldier's Peak": "士兵峰",
    "the Silent Plains": "寂静平原", "the Brecilian Forest": "布雷西利亚森林",
    "the Bannorn": "班恩领", "the Frostbacks": "霜背山脉", "the Vimmark Mountains": "维马克山脉",
    "the Waking Sea": "觉醒之海", "the Calenhad": "卡伦哈德", "Lake Calenhad": "卡伦哈德湖",
    "the Nevarran Plains": "尼瓦拉平原", "the Velabanchel": "维拉班切尔",
    "the Spiral of Faith": "信仰之螺旋", "the Blackmarsh": "黑沼",
    "the Western Approach": "西部荒径", "the Exalted Plains": "崇高平原",
    "the Emerald Graves": "翡翠墓园", "the Forbidden Oasis": "禁地绿洲",
    "the Storm Coast": "风暴海岸", "the Hinterlands": "内陆", "Ferelden": "费罗登",
    "Orlais": "奥莱", "Nevarra": "尼瓦拉", "Rivain": "里瓦伊", "Antiva": "安提瓦",
    "Tevinter": "特文特", "Anders": "安德斯", "the Free Marches": "自由行省",
    "Free Marches": "自由行省",
}

CULTURE = {
    "tradition": "传统", "heritage": "传承", "cultural language": "文化语言",
    "innovation": "文化创新", "naming convention": "命名惯例", "cultural pillar": "文化支柱",
    "era": "时代", "aesthetic": "美学", "ethos": "民族精神", "foundation": "根基",
    "language": "语言", "traditions": "传统", "heritages": "传承", "cultures": "文化",
    "cultural": "文化的", "martial": "尚武", "religious": "宗教", "economic": "经济",
    "diplomatic": "外交", "worldly": "入世", "learned": "博学", "mystical": "神秘",
    "adaptive": "适应", "stalwart": "坚毅", "frontier": "边疆", "urban": "城市",
    "nomadic": "游牧", "sedentary": "定居", "harmonious": "和睦", "aggressive": "好战",
    "Alamarri": "阿拉玛瑞", "Chasind": "查辛德", "Avvar": "阿瓦尔",
    "Thedas": "塞达斯", "Elvhen": "精灵", "Dwarven": "矮人", "Human": "人类",
    "Neromenian": "内罗梅尼亚", "Hacian": "哈西安", "Orth": "奥尔斯",
    "Planasene": "普拉纳塞恩", "Daefad": "戴法德", "Ciriane": "西里亚尼",
    "Vollen": "沃伦", "Antivan": "安提瓦", "Rivaini": "里瓦伊", "Calenhad": "卡伦哈德",
    "Fereldan": "费罗登", "Nevarran": "尼瓦兰", "Orlesian": "奥莱", "Tevene": "特文特",
    "Andrastian": "安德拉丝特", "Andrastianism": "安德拉丝特教",
}

GENERIC = {
    "county": "伯爵领", "duchy": "公国", "duke": "公爵", "count": "伯爵",
    "countess": "伯爵夫人", "baron": "男爵", "barony": "男爵领", "baroness": "男爵夫人",
    "king": "国王", "kingdom": "王国", "queen": "女王", "emperor": "皇帝",
    "empire": "帝国", "prince": "亲王", "princess": "公主", "lord": "领主",
    "lady": "夫人", "court": "宫廷", "council": "议会", "councilor": "议臣",
    "court position": "宫廷职位", "title": "头衔", "realm": "领地", "realm capital": "首都",
    "event": "事件", "decision": "决策", "activity": "活动", "artifact": "神器",
    "building": "建筑", "modifier": "修正", "struggle": "纷争", "succession law": "继承法",
    "government": "政体", "faith": "信仰", "religion": "宗教", "culture": "文化",
    "house": "家族", "dynasty": "家族", "clan": "氏族", "tribe": "部落",
    "order": "骑士团", "holy order": "神圣骑士团", "knight": "骑士",
    "banner": "旗帜", "realm capital": "都城", "capital": "都城",
    "province": "行省", "region": "地区", "the capital": "都城",
}


def main():
    names = dict(T.OVERRIDES)
    out = {
        "names": names,
        "religion": RELIGION,
        "culture": CULTURE,
        "place": PLACE,
        "generic": GENERIC,
    }
    dst = os.path.join(ROOT, "docs", "glossary.json")
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(dst, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    total = sum(len(v) for v in out.values())
    print(f"wrote {dst}  total terms={total}  (names={len(names)})")


if __name__ == "__main__":
    main()
