#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DA:TaW 家族名/人名音译引擎
三步法: 特例查表(龙腾官方/通用标准) -> 音节规则音译 -> 文化风格化
输入: 英文名 + 文化标签 -> 输出: 规范中文(目标 2-4 字)
"""
import re, os, csv, sys

ROOT = r"D:/practice(练习)/web/Dragon-Age-Thedas-at-War---Chinese-Translate/Dragon-Age-Thedas-at-War---Chinese-Translate"
ORIG = r"D:/steam/steamapps/workshop/content/1158310/3767974559/common/culture/name_lists"
HAN_DYN = os.path.join(ROOT, "localization/replace/simp_chinese/dynasties")
HAN_NAMES = os.path.join(ROOT, "localization/replace/simp_chinese/names")
HAN_NL = os.path.join(ROOT, "common/culture/name_lists")
DOCS = os.path.join(ROOT, "docs")
os.makedirs(DOCS, exist_ok=True)

# ---------------- 特例表: 龙腾本体官方/通行译名 + 通用中世纪名标准译名 ----------------
OVERRIDES = {
    # ===== Dragon Age 本体专有(官方/通行, 以游民星空/百科为准, 统一用字) =====
    "Cousland": "哥斯兰", "Ferelden": "费罗登", "Theirin": "瑟林", "Orlais": "奥莱",
    "Highever": "海沃", "Cailan": "凯兰", "Loghain": "洛根", "Alistair": "亚力斯塔尔",
    "Wynne": "温妮", "Mahariel": "玛哈瑞尔", "Tabris": "塔布里斯", "Surana": "苏拉娜",
    "Cadash": "卡达许", "Tevinter": "特文特", "Denerim": "德内里姆", "Orzammar": "奥兹玛",
    "Qunari": "夸纳瑞", "Amell": "阿梅尔", "MacTir": "麦克提尔", "Mactir": "麦克提尔",
    "Trevelyan": "崔凡尼", "Arainai": "阿瑞奈", "Pavus": "帕弗斯", "Thedas": "塞达斯",
    "Andraste": "安德拉丝特", "Chasind": "查辛德", "Alamarri": "阿拉玛瑞", "Nevarra": "尼瓦拉",
    "Rivain": "里瓦伊", "Antiva": "安提瓦", "Fereldan": "弗里尔登", "Maric": "马里克",
    "Calenhad": "卡伦哈德", "Caedmon": "凯德蒙", "Aebbing": "埃宾", "Adamant": "坚钢",
    "Aeducan": "艾杜卡恩", "Bhelen": "贝伦", "Harrowmont": "哈罗蒙特", "Branka": "布兰卡",
    "Paragon": "帕拉贡", "Brosca": "布罗斯卡", "Hawke": "霍克", "Fenris": "芬里斯",
    "Merrill": "梅莉尔", "Isabela": "伊莎贝拉", "Varric": "瓦里克", "Cassandra": "卡桑德拉",
    "Solas": "索拉斯", "Dorian": "多里安", "IronBull": "铁牛", "Cole": "科尔", "Sera": "瑟拉",
    "Blackwall": "黑墙", "Josephine": "约瑟芬", "Morrigan": "莫莉甘", "Leliana": "莉莉安娜",
    "Cullen": "卡伦", "Vivienne": "薇薇安", "Bryland": "布莱兰", "Hess": "赫斯",
    "Rendon": "伦登", "Teagan": "提根", "Eamon": "伊蒙", "Rowan": "罗万", "Sophie": "索菲",
    "Glorian": "格洛里安", "Meghren": "梅格伦", "Celene": "塞琳", "Gaspard": "加斯帕",
    "Briala": "布里阿拉", "Florian": "弗洛里安", "Fen'harel": "芬哈勒", "Sylaise": "西莱丝",
    "June": "朱恩", "Elgar'nan": "埃尔加南", "Mythal": "米瑟尔", "Dirthamen": "迪尔萨门",
    "Forgotten": "遗忘", "Andruil": "安德鲁伊尔", "Falon'Din": "法隆丁", "Sera": "瑟拉",
    "Valta": "瓦尔塔", "Shaperate": "塑造者", "Valamyr": "瓦拉米尔", "Honnleath": "霍恩利斯",
    "Viddasala": "维达萨拉", "Corypheus": "科里菲斯", "Tamas": "塔玛斯", "Gereon": "格隆",
    "Tyrdda": "提尔达", "Urthemiel": "乌尔塞米尔", "Rivaini": "里瓦伊", "Antivan": "安提瓦",
    "Nevarran": "尼瓦兰", "Orlesian": "奥莱", "Fereldan": "费罗登", "Tevene": "特文特",
    "Avvar": "阿瓦尔", "Chantry": "教会", "Maker": "造物主", "Darkspawn": "枯潮",
    "GreyWarden": "灰袍守望者", "Grey": "灰", "Warden": "守望者", "Dalcash": "达尔卡什",
    "KalSharok": "卡尔沙洛克", "Kal": "卡尔", "Sharok": "沙洛克", "Orzammar": "奥兹玛",
    "Hossberg": "霍斯伯格", "Ansburg": "安斯堡", "Montfort": "蒙特福特", "Vonthalis": "冯塔利斯",
    "Ander": "安德", "Anderfels": "安德费尔斯", "NevarraCity": "尼瓦拉城", "Mark": "马克",
    # ===== 通用中世纪/CK3 框架名(标准译名) =====
    "Abel": "亚伯", "Abelas": "阿贝拉斯", "Adelaide": "阿德莱德", "Adela": "阿德拉",
    "Adel": "阿德尔", "Adal": "阿达尔", "Adalene": "阿德琳", "Adalinde": "阿德琳德",
    "Adallinda": "阿达琳达", "Adara": "阿达拉", "Adas": "阿达斯", "Ademar": "阿德玛",
    "Adrien": "阿德里安", "Aerona": "艾罗娜", "Agnar": "阿格纳", "Agnarr": "阿格纳",
    "Agness": "阿格尼斯", "Aimee": "艾梅", "Aimfee": "艾米", "Achille": "阿希尔",
    "Adele": "阿黛尔", "Albofreda": "阿尔伯弗蕾达", "Alda": "阿尔达", "Aldegona": "阿尔德戈娜",
    "Aldenon": "阿尔德农", "Aleyn": "阿莱恩", "Alfarin": "阿尔法林", "Aliberta": "阿尔伯塔",
    "Alisse": "阿利斯", "Almodis": "阿尔莫迪斯", "Alvar": "阿尔瓦", "Alvarado": "阿尔瓦拉多",
    "Alvarez": "阿尔瓦雷斯", "Alaric": "阿拉里克", "Alice": "爱丽丝", "Alain": "阿兰",
    "Alan": "阿兰", "Alana": "阿兰娜", "Alphonse": "阿方斯", "Ambrose": "安布罗斯",
    "Ambrosia": "安布罗西亚", "Ameridan": "阿梅里丹", "Ameridaras": "阿梅里达拉斯",
    "Amethyste": "阿梅西丝特", "Amandine": "阿曼丁", "Amara": "阿玛拉", "Amelda": "阿梅尔达",
    "Albric": "阿尔布里克", "Albrada": "阿尔布拉达", "Aldebrant": "阿尔德布兰特",
    "Alerae": "阿莱蕾", "Alerion": "阿莱里昂", "Alesone": "阿莱松", "Alienor": "阿丽安诺",
    "Alli": "阿莉", "Allissa": "阿莉莎", "Althon": "阿尔森", "Andras": "安德拉斯",
    "Boyet": "博耶", "Calder": "卡尔德", "Caravu": "卡拉武", "Airent": "艾伦特",
    "Alamar": "阿拉玛", "Alcacer": "阿尔卡塞尔", "AlcEdine": "阿尔塞丁", "Aldebrant": "阿尔德布兰特",
    "Alidare": "阿利达尔", "Alhanan": "阿尔哈南", "Alisierions": "阿利西里昂", "Allain": "阿兰",
    "Allegri": "阿莱格里", "Allenish": "阿莱尼什", "Allucingoli": "阿卢辛戈利", "Almas": "阿尔马斯",
    "AlumErt": "阿卢姆尔特", "Abner": "阿布纳", "Abrahil": "阿布拉希尔", "Abram": "阿布拉姆",
    "Abreceau": "阿布雷索", "Abycille": "阿比西尔", "Achab": "阿哈布", "Aclassi": "阿克拉西",
    "Acutis": "阿库蒂斯", "Adaire": "阿戴尔", "Aeducan": "艾杜卡恩", "Adahlenansal": "阿达赫伦萨尔",
    "Adaling": "阿达林", "Aehrenthal": "埃伦塔", "Aelling": "埃林", "Aetheling": "埃瑟林",
    "Afsaana": "阿夫萨娜", "Agorian": "阿戈里安", "Agur": "阿古尔", "Aigle": "艾格",
    "Aigleton": "艾格顿", "Alcacer_do_Sal": "阿尔卡塞尔杜萨尔", "Aelling": "埃林",
    "Eadrek": "伊德雷克", "Eldrek": "埃尔德雷克", "Hilson": "希尔森", "Kerdik": "凯迪克",
    "Kevan": "凯万", "Kynewulf": "基纽夫", "Lyulf": "柳夫", "Metez": "梅特兹", "Novas": "诺瓦斯",
    "Oerik": "奥里克", "Oswulf": "奥斯武夫", "Stalgard": "斯塔尔加德", "Vengest": "文杰斯特",
    "Warrek": "瓦雷克", "Witred": "维特雷德", "Althild": "阿尔希尔", "Binthus": "宾瑟斯",
    "Caddoc": "卡多克", "Dagnar": "达格纳", "Edda": "埃达", "Gorim": "戈林", "Hilda": "希尔达",
    "Milda": "米尔达", "Rurik": "鲁里克", "Sigrund": "西格隆德", "Thora": "索拉", "Ygritte": "伊格丽特",
    "Branka": "布兰卡", "Dulin": "杜林", "Endrin": "恩德林", "Gaven": "加文", "Hedda": "赫达",
    "Rica": "里卡", "Trian": "特里安", "Venarch": "韦纳克", "Whet": "维特",
    # ===== 第二批补缺: DA 角色官方/通行译名 =====
    "Zevran": "泽弗兰", "Oghren": "奥格伦", "Irving": "厄文", "Uldred": "乌尔德雷德",
    "Greagoir": "格里高伊尔", "Jowan": "乔万", "Riordan": "里奥登", "Nathaniel": "纳撒尼尔",
    "Donnic": "唐尼克", "Bodahn": "博丹", "Sandral": "桑德拉尔", "Lily": "莉莉",
    "Fergus": "弗格斯", "Vaughan": "沃恩", "Niall": "尼尔", "Duncan": "邓肯",
    "Howe": "豪", "Flemeth": "弗莱玛斯", "Anora": "阿诺拉", "Sten": "斯坦",
    "Shale": "莎尔", "Anders": "安德斯", "Justice": "正义", "Sigrun": "西格伦",
    "Aveline": "艾弗琳", "Marethari": "玛蕾莎丽", "Zathrian": "扎斯里安", "Velanna": "维兰娜",
    "Athenril": "阿瑟尼尔", "Annamaria": "安娜玛丽亚", "Aristide": "阿里斯蒂德",
    "Aurelian": "奥雷利安", "Baldassare": "巴尔达萨雷", "Barnabas": "巴纳巴斯",
    "Beaulieu": "博利厄", "Adelheide": "阿德尔海德", "Aloicious": "阿洛伊修斯",
    "Bandelor": "班德洛尔", "Andarateia": "安达拉蒂亚", "Harrowmont": "哈罗蒙特",
    "Aeducan": "艾杜卡恩", "Trian": "特里安", "Lanaya": "兰娜雅", "Bhelen": "贝伦",
    "Cammen": "卡门", "Gheyna": "盖娜", "Varathorn": "瓦拉索恩", "Elora": "埃洛拉",
    "Dailish": "达利什", "Keeper": "守护者", "Warden": "守望者", "Arlessa": "女领主",
    "Arl": "领主", "Teyrn": "提恩", "Bann": "藩王", "Ser": "爵士",
    # ===== 第三批补缺: 通行/标准译名(常见西方人名) =====
    "Dante": "但丁", "Earl": "厄尔", "Earnest": "欧内斯特", "Fernan": "费尔南",
    "Fernao": "费尔南多", "Fisher": "费舍尔", "Granger": "格兰杰", "Heather": "希瑟",
    "Keller": "凯勒", "Holden": "霍尔登", "Lloyd": "劳埃德", "Rayan": "拉延",
    "Reiner": "赖纳", "Rupert": "鲁珀特", "Terrence": "特伦斯", "Walder": "瓦尔德",
    "Unger": "昂格尔", "Colbert": "科尔伯特", "Crescens": "克雷森斯", "Prosper": "普罗斯珀",
    "Hermelin": "赫梅林", "Herve": "埃尔韦", "Marceau": "马尔索", "Meursault": "默索",
    "Deirde": "迪尔德丽", "Perrin": "佩兰", "Erlina": "埃莉娜", "Erden": "埃尔登",
    "Ether": "埃瑟", "Galten": "加尔滕", "Osher": "奥舍", "Renke": "伦克",
    "Ricter": "里克特", "Velker": "维尔克", "Verland": "韦兰", "Vertis": "韦尔蒂斯",
    "Zerlinda": "泽琳达", "Jammer": "贾默", "Kelder": "凯尔德", "Keir": "基尔",
    "Leske": "莱斯克", "Lynden": "林登", "Nester": "内斯特", "Qerth": "克尔斯",
    "Anke": "安克", "Anwer": "安维尔", "Calpernia": "卡尔珀尼亚", "Ciskera": "奇斯凯拉",
    "Condesa": "孔德萨", "Corimer": "科里默", "Dernal": "德纳尔", "Derren": "德伦",
    "Farinden": "法林登", "Freyette": "弗雷特", "Fulbert": "富尔伯特", "Gherlen": "格尔伦",
    "Hyndel": "欣德尔", "Isseya": "伊塞亚", "Jelden": "杰尔登", "Kerrwig": "克尔维格",
    "Lantena": "兰泰纳", "Minderel": "明德雷尔", "Penteri": "彭泰里", "Perrine": "佩林",
    "Zaldereon": "扎尔德龙", "Ceorlic": "基奥利克", "Liese": "莉泽", "Lourenco": "洛伦索",
    "Reynerius": "雷内里乌斯", "Blanche": "布兰奇", "Elodie": "埃洛迪",
    "Almeric": "阿尔梅里", "Celsa": "塞尔萨", "Darrian": "达里安", "Lamarr": "拉玛",
    "Magarl": "马加尔", "Marlein": "玛琳", "Klera": "克莱拉", "Scaea": "斯卡娅",
    "Vaea": "瓦娅", "Czibor": "齐博尔", "Kaitlyn": "凯特琳", "Cuilinn": "奎林",
    "Bonnie": "邦妮", "Sinclair": "辛克莱尔", "Friedal": "弗里达尔", "Tara": "塔拉",
    "Guillen": "吉列恩", "Flavia": "弗拉维娅", "Antonia": "安东尼娅", "Victoria": "维多利亚",
    "Chloe": "克洛伊", "Faith": "费丝", "Neel": "尼尔", "Mourao": "莫朗",
}

# ---------------- 音节表 ----------------
VOWEL = {'a': '阿', 'e': '厄', 'i': '伊', 'o': '奥', 'u': '乌', 'y': '伊'}
DIP = {'ai': '艾', 'ae': '艾', 'au': '奥', 'ay': '艾', 'ea': '伊', 'ee': '伊', 'ei': '伊',
       'eo': '奥', 'ia': '娅', 'ie': '伊', 'io': '奥', 'iu': '尤', 'oa': '奥', 'oe': '奥',
       'oi': '奥伊', 'oo': '乌', 'ou': '奥', 'ua': '乌', 'ue': '乌', 'ui': '维', 'eu': '奥',
       'ey': '艾', 'ye': '耶', 'yo': '约', 'yu': '尤', 'ya': '娅'}
CONS = {'b': '布', 'c': '克', 'd': '德', 'f': '弗', 'g': '格', 'h': '赫', 'j': '杰', 'k': '克',
        'l': '尔', 'm': '姆', 'n': '恩', 'p': '普', 'q': '克', 'r': '尔', 's': '斯', 't': '特',
        'v': '夫', 'w': '维', 'x': '克斯', 'z': '兹', 'th': '斯', 'sh': '什', 'ch': '奇',
        'ph': '弗', 'qu': '夸', 'ng': '恩', 'sc': '斯', 'sch': '什', 'ck': '克', 'rh': '尔',
        'wr': '尔', 'kn': '恩', 'ps': '普斯', 'tr': '特', 'dr': '德', 'br': '布', 'cr': '克',
        'gr': '格', 'pr': '普', 'pl': '普', 'cl': '克', 'gl': '格', 'bl': '布', 'st': '斯',
        'sp': '斯', 'str': '斯', 'fr': '弗', 'fl': '弗', 'sl': '斯', 'sn': '斯', 'sm': '斯', 'sw': '斯',
        'bj': '比', 'sk': '斯', 'nd': '恩', 'rk': '尔', 'rl': '尔', 'lm': '姆', 'ld': '尔德',
        'nt': '恩', 'mp': '姆', 'lt': '尔特', 'ft': '夫特', 'ct': '克特', 'pt': '普特',
        'rt': '尔特', 'rn': '伦', 'ln': '伦', 'ks': '克斯', 'ts': '茨', 'mb': '姆',
        'rd': '尔德', 'rs': '尔斯', 'lb': '尔布', 'lf': '尔夫', 'lk': '尔克', 'lp': '尔普',
        'ls': '尔斯', 'ngth': '恩斯', 'nk': '恩克'}
SYLL = {
    # CV
    'ba': '巴', 'be': '贝', 'bi': '比', 'bo': '博', 'bu': '布', 'by': '比',
    'ca': '卡', 'ce': '塞', 'ci': '西', 'co': '科', 'cu': '库', 'cy': '西',
    'da': '达', 'de': '德', 'di': '迪', 'do': '多', 'du': '杜', 'dy': '迪',
    'fa': '法', 'fe': '费', 'fi': '菲', 'fo': '佛', 'fu': '弗', 'fy': '菲',
    'ga': '加', 'ge': '格', 'gi': '吉', 'go': '戈', 'gu': '古', 'gy': '吉',
    'ha': '哈', 'he': '赫', 'hi': '希', 'ho': '霍', 'hu': '胡', 'hy': '希',
    'ja': '贾', 'je': '杰', 'ji': '吉', 'jo': '乔', 'ju': '朱', 'jy': '吉',
    'ka': '卡', 'ke': '凯', 'ki': '基', 'ko': '科', 'ku': '库', 'ky': '基',
    'la': '拉', 'le': '勒', 'li': '利', 'lo': '洛', 'lu': '卢', 'ly': '利',
    'ma': '玛', 'me': '梅', 'mi': '米', 'mo': '莫', 'mu': '穆', 'my': '米',
    'na': '纳', 'ne': '内', 'ni': '尼', 'no': '诺', 'nu': '努', 'ny': '尼',
    'pa': '帕', 'pe': '佩', 'pi': '皮', 'po': '波', 'pu': '普', 'py': '皮',
    'ra': '拉', 're': '雷', 'ri': '里', 'ro': '罗', 'ru': '鲁', 'ry': '里',
    'sa': '萨', 'se': '塞', 'si': '西', 'so': '索', 'su': '苏', 'sy': '西',
    'ta': '塔', 'te': '特', 'ti': '提', 'to': '托', 'tu': '图', 'ty': '提',
    'va': '瓦', 've': '维', 'vi': '维', 'vo': '沃', 'vu': '武', 'vy': '维',
    'wa': '瓦', 'we': '韦', 'wi': '维', 'wo': '沃', 'wu': '武', 'wy': '维',
    'xa': '克萨', 'xe': '克塞', 'xi': '克西', 'xo': '克索', 'xu': '克苏',
    'ya': '娅', 'ye': '耶', 'yi': '伊', 'yo': '约', 'yu': '尤', 'za': '扎', 'ze': '泽',
    'zi': '齐', 'zo': '佐', 'zu': '祖',
    # CCV
    'bra': '布拉', 'bre': '布雷', 'bri': '布里', 'bro': '布罗', 'bru': '布鲁',
    'bla': '布拉', 'ble': '布莱', 'bli': '布利', 'blo': '布洛', 'blu': '布鲁',
    'cra': '克拉', 'cre': '克雷', 'cri': '克里', 'cro': '克罗', 'cru': '克鲁',
    'cla': '克拉', 'cle': '克莱', 'cli': '克利', 'clo': '克洛', 'clu': '克卢',
    'dra': '德拉', 'dre': '德雷', 'dri': '德里', 'dro': '德罗', 'dru': '德鲁',
    'fra': '弗拉', 'fre': '弗雷', 'fri': '弗利', 'fro': '弗罗', 'fru': '弗鲁',
    'fla': '弗拉', 'fle': '弗莱', 'fli': '弗利', 'flo': '弗洛', 'flu': '弗卢',
    'gra': '格拉', 'gre': '格雷', 'gri': '格里', 'gro': '格罗', 'gru': '格卢',
    'gla': '格拉', 'gle': '格莱', 'gli': '格利', 'glo': '格洛', 'glu': '格卢',
    'pla': '普拉', 'pre': '普雷', 'pri': '普里', 'pro': '普罗', 'pru': '普鲁',
    'sta': '斯塔', 'ste': '斯特', 'sti': '斯蒂', 'sto': '斯托', 'stu': '斯图',
    'spa': '斯帕', 'spe': '斯佩', 'spi': '斯皮', 'spo': '斯波', 'spu': '斯普',
    'stra': '斯特拉', 'stre': '斯特雷', 'stri': '斯特里', 'stro': '斯特罗',
    'tha': '萨', 'the': '斯', 'thi': '西斯', 'tho': '索', 'thu': '苏',
    'sha': '沙', 'she': '谢', 'shi': '希', 'sho': '绍', 'shu': '舒',
    'cha': '查', 'che': '奇', 'chi': '奇', 'cho': '乔', 'chu': '楚',
    'pha': '法', 'phe': '费', 'phi': '菲', 'pho': '佛', 'phu': '弗',
    'qua': '夸', 'que': '奎', 'qui': '奎', 'quo': '阔',
    'nga': '恩加', 'nge': '恩格', 'ngi': '恩吉', 'ngo': '恩戈', 'ngu': '恩古',
    'scha': '沙', 'sche': '谢', 'schi': '希', 'scho': '绍', 'schu': '舒',
    'tra': '特拉', 'tre': '特雷', 'tri': '特里', 'tro': '特罗', 'tru': '特鲁',
    'psa': '普萨', 'pse': '普塞', 'psi': '普西', 'pso': '普索', 'psu': '普苏',
    # 词首 l/r 双元音与常见尾缀（Lain->莱恩, Remy->雷米, Karen->卡伦, son->森）
    'lai': '莱', 'lay': '莱', 'len': '伦', 'lin': '琳', 'lan': '兰', 'lon': '隆',
    'lea': '莉', 'lia': '莉娅', 'lio': '利奥', 'lor': '洛尔', 'ley': '莱', 'leo': '莱昂',
    'rai': '赖', 'ray': '雷', 'ren': '伦', 'rin': '林', 'ran': '兰', 'ron': '龙',
    'rei': '蕾', 'roa': '罗', 'rio': '里奥', 'rue': '吕', 'rya': '里娅', 'roy': '罗伊',
    'son': '森', 'san': '桑', 'sin': '辛', 'sun': '孙', 'sen': '森', 'dan': '丹',
    'ton': '顿', 'tin': '廷', 'tan': '坦', 'den': '登', 'ven': '文', 'van': '万', 'vin': '文',
    'mar': '玛尔', 'mel': '梅尔', 'mil': '米尔', 'mor': '莫尔', 'mur': '穆尔',
    'gal': '加尔', 'gar': '加尔', 'ger': '格尔', 'gil': '吉尔', 'gon': '贡',
    'ber': '伯尔', 'bert': '伯特', 'hard': '哈德', 'wald': '沃尔德', 'ric': '里克',
    'bert': '伯特', 'field': '菲尔德', 'mund': '蒙德', 'mund': '蒙德',
    # 词首 l/r + 元音组（y 也算元音时会拉长元音组，须整段收录）
    'lie': '莉', 'loy': '洛伊', 'lou': '卢', 'lui': '路易', 'loi': '洛伊',
    'ree': '莉', 'rey': '雷', 'ruy': '鲁伊', 'rie': '莉', 'raya': '拉亚',
    # C+双元音 家族（-ia/-iu/-au/-ai/-ie/-io，Ariana->阿里娅纳, Flavius->弗拉维乌斯）
    'ria': '里娅', 'via': '维娅', 'nia': '妮娅', 'sia': '西娅', 'nea': '妮娅',
    'cia': '西娅', 'dria': '德里娅', 'dia': '迪娅', 'tia': '蒂娅', 'thia': '蒂娅',
    'pia': '皮娅', 'stia': '斯蒂娅', 'bia': '比娅', 'mia': '米娅', 'sea': '西娅',
    'riu': '里乌', 'niu': '尼乌', 'liu': '利乌', 'viu': '维乌', 'giu': '吉乌',
    'xiu': '克西乌', 'driu': '德里乌', 'siu': '西乌', 'diu': '迪乌', 'tiu': '提乌',
    'clau': '克劳', 'fau': '福', 'vau': '沃', 'nau': '诺', 'lau': '劳', 'mou': '莫',
    'cai': '凯', 'kai': '凯', 'fai': '法伊', 'mai': '梅', 'may': '梅', 'mae': '梅',
    'clai': '克莱', 'sae': '塞', 'cui': '奎', 'cie': '西', 'sley': '斯莱',
    'nie': '妮', 'die': '迪', 'gie': '吉', 'trie': '特里', 'rio': '里奥',
    'cio': '西奥', 'fio': '菲奥', 'mio': '米奥', 'dio': '迪奥', 'moi': '莫伊',
    'mee': '米', 'mya': '米娅', 'mui': '穆伊', 'sna': '斯纳', 'brya': '布赖',
    'nee': '尼',
}

CULTURE_MAP = {
    'elvish': 'elvish', 'dwarva': 'dwarven', 'alamarri': 'human', 'antivan': 'human',
    'ciriane': 'human', 'daefad': 'human', 'hacian': 'human', 'neromenian': 'human',
    'orth': 'human', 'planasene': 'human', 'rivaini': 'human', 'vollen': 'human',
}


# 元音组 + 尾 r 音节（ar/er/ir/or/ur/ear...）→ 中文
V_R = {'ar': '阿尔', 'er': '尔', 'ir': '伊尔', 'or': '奥尔', 'ur': '乌尔',
       'ear': '厄尔', 'our': '奥尔', 'air': '艾尔', 'are': '阿尔', 'ire': '艾尔',
       'ore': '奥尔', 'ure': '乌尔', 'yr': '伊尔', 'eer': '伊尔', 'ier': '伊尔'}


def split_cons(c):
    """把辅音簇从右往左贪心拆成 CONS 已知组合（如 ndr -> n+dr, nstr -> n+str）"""
    if not c:
        return []
    if c in CONS or len(c) <= 1:
        return [c]
    parts = []
    i = len(c)
    while i > 0:
        matched = False
        for L in (4, 3, 2, 1):
            if i >= L and c[i - L:i] in CONS:
                parts.insert(0, c[i - L:i])
                i -= L
                matched = True
                break
        if not matched:
            parts.insert(0, c[i - 1:i])
            i -= 1
    return parts


def split_syl(w):
    """按 (辅音簇列表, 元音组) 切分；元音组可吸收尾部 r；双写辅音折叠"""
    out = []
    i = 0
    n = len(w)
    while i < n:
        c = ''
        while i < n and w[i] not in 'aeiouy':
            c += w[i]; i += 1
        v = ''
        while i < n and w[i] in 'aeiouy':
            v += w[i]; i += 1
        # 词尾 r 不吸收（非卷舌音，Potter->波特, Gunnar->古纳尔）；仅当 r 后跟辅音(词中)时并入元音组
        # r 后跟词尾 l/r 时也不吸收（carl->卡+尔, 避免 卡尔尔）
        if i < n and w[i] == 'r' and i + 1 < n and w[i + 1] not in 'aeiouy' \
                and not (w[i + 1] in 'lr' and i + 2 == n):
            v += 'r'; i += 1
        # 双写辅音折叠（ll→l、nn→n 等）
        if len(c) > 1:
            cc = ''
            prev = ''
            for ch in c:
                if ch != prev:
                    cc += ch
                prev = ch
            c = cc
        out.append((split_cons(c), v))
    return out


def transliterate(name, culture='human', max_len=4):
    # 贵族姓氏前缀 "of X" -> 德·X（法语式 de/d'）
    if name.lower().startswith('of '):
        return '德·' + transliterate(name[3:].strip(), culture, max_len)
    key = re.sub(r'[^A-Za-z]', '', name)
    if key in OVERRIDES:
        return OVERRIDES[key]
    if key.lower() in OVERRIDES:
        return OVERRIDES[key.lower()]
    w = key.lower()
    syls = split_syl(w)
    # 哑音词尾 e：最后一个音节 v=='e' 且前面还有音节时忽略
    if len(syls) > 1 and syls[-1][1] == 'e' and not syls[-1][0]:
        syls = syls[:-1]
    hans = []
    for c_list, v in syls:
        if not v:
            for c in c_list:
                han = CONS.get(c, '')
                if han:
                    hans.append(han)
            continue
        # 词首 e/er：先试"辅音+e"音节（re->雷, me->梅, be->贝...）；纯 e/er 开头读"埃/埃尔"
        # 有辅音前缀且无音节命中时（fer 等）落到常规规则（fer->费尔），不走"埃"兜底
        if v in ('e', 'er') and len(hans) == 0:
            seg0 = (c_list[-1] if c_list else '') + v
            if seg0 in SYLL:
                han = SYLL[seg0]
            elif seg0 in DIP:
                han = DIP[seg0]
            elif not c_list:
                han = '埃尔' if v == 'er' else '埃'
            else:
                han = None
            if han is not None:
                for c in c_list[:-1]:
                    pre = CONS.get(c, '')
                    if pre:
                        han = pre + han
                hans.append(han)
                continue
        seg = (c_list[-1] if c_list else '') + v
        if seg in SYLL:
            han = SYLL[seg]
        elif v in V_R:
            if c_list:
                # 辅音+元音+r: 用 C+元音 再加"尔" (carl->卡尔, fern->费尔, gordon->戈尔登)
                stem = c_list[-1] + v[:-1]
                if stem in SYLL:
                    han = SYLL[stem] + '尔'
                else:
                    han = CONS.get(c_list[-1], '') + '尔'
            else:
                han = V_R[v]
        elif v in DIP:
            han = (CONS.get(c_list[-1], '') if c_list else '') + DIP[v]
        else:
            han = (CONS.get(c_list[-1], '') if c_list else '') + VOWEL.get(v[0], '')
        # 前缀辅音（除最后一个用于拼音节的外）
        for c in c_list[:-1]:
            pre = CONS.get(c, '')
            if pre:
                han = pre + han
        hans.append(han)
    res = ''.join(hans)
    if not res:
        return name
    # 长度控制: 目标 2-max_len 字
    if len(res) > max_len:
        res = res[:max_len]
    # 文化风格化(轻量)
    if culture == 'elvish':
        if res.endswith('尔'):
            res = res[:-1] + '莉'
        if res.endswith('斯'):
            res = res[:-1] + '丝'
    elif culture == 'dwarven':
        if res.endswith('尔'):
            res = res[:-1] + '伦'
        if res.endswith('德'):
            res = res[:-1] + '铎'
    return res


def grab_block_values(txt, block):
    pat = re.escape(block) + r'\s*=\s*\{'
    m = re.search(pat, txt)
    if not m:
        return []
    i = m.end() - 1
    depth = 0
    body = []
    while i < len(txt):
        c = txt[i]
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                break
        body.append(c)
        i += 1
    return re.findall(r'"([^"]+)"', ''.join(body))


def grab_block_spans(txt, block):
    """返回块内每个引号串(内容)的绝对字符区间 list[(start,end)]"""
    pat = re.escape(block) + r'\s*=\s*\{'
    m = re.search(pat, txt)
    if not m:
        return []
    i = m.end() - 1
    depth = 0
    spans = []
    while i < len(txt):
        c = txt[i]
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                break
        elif c == '"':
            j = i + 1
            while j < len(txt) and txt[j] != '"':
                j += 1
            spans.append((i + 1, j))
            i = j
        i += 1
    return spans


def grab_block_tokens_spans(txt, block):
    """返回块内中英文词(排除 dynn_/数字)的绝对字符区间。name_lists 的 male/female 为裸词(无引号)。"""
    pat = re.escape(block) + r'\s*=\s*\{'
    m = re.search(pat, txt)
    if not m:
        return []
    i = m.end() - 1
    depth = 0
    spans = []
    buf = []
    while i < len(txt):
        c = txt[i]
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                break
        if c == '#':
            while i < len(txt) and txt[i] != '\n':
                i += 1
            if buf:
                spans.append((buf[0], i)); buf = []
            continue
        if c in ' \t\r\n' or c in '{}' or c == '"' or c == '=':
            if buf:
                spans.append((buf[0], i)); buf = []
        else:
            buf.append(i)
        i += 1
    if buf:
        spans.append((buf[0], len(txt)))
    out = []
    for (s, e) in spans:
        tok = txt[s:e]
        if tok.startswith('dynn_') or tok.isdigit():
            continue
        out.append((s, e))
    return out


def yml_keys(path):
    keys = []
    for line in open(path, encoding='utf-8'):
        m = re.match(r'\s*([A-Za-z][\w\'’]*)\s*:\s*\d*\s*"', line)
        if m:
            keys.append(m.group(1))
    return keys


# ---------------- 子命令: table (生成对照表草案) ----------------
def cmd_table():
    data = {'name_list': [], 'dynasty': [], 'character': []}
    # 1) name_lists 的 male/female (文化明确)
    for fn in sorted(os.listdir(ORIG)):
        if not fn.startswith('DATAW_') or not fn.endswith('.txt'):
            continue
        cult = CULTURE_MAP.get(fn[6:-4], 'human')
        txt = open(os.path.join(ORIG, fn), encoding='utf-8').read()
        for block in ('male_names', 'female_names'):
            for (s, e) in grab_block_tokens_spans(txt, block):
                nm = txt[s:e]
                data['name_list'].append((fn[6:-4], nm, cult, transliterate(nm, cult)))
    # 2) dynasties yml 键 (排除 dynnp_ 前缀)
    for fn in os.listdir(HAN_DYN):
        if not fn.endswith('.yml'):
            continue
        for k in yml_keys(os.path.join(HAN_DYN, fn)):
            if k.startswith('dynnp_'):
                continue
            base = k[5:] if k.startswith('dynn_') else k
            data['dynasty'].append(('', base, 'human', transliterate(base, 'human', 6)))
    # 3) characters yml 键
    for fn in os.listdir(HAN_NAMES):
        if not fn.endswith('.yml'):
            continue
        for k in yml_keys(os.path.join(HAN_NAMES, fn)):
            data['character'].append(('', k, 'human', transliterate(k, 'human')))

    # CSV 完整
    out_csv = os.path.join(DOCS, '译名对照表.csv')
    with open(out_csv, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['类别', '来源文件', '英文原名', '文化', '建议中文'])
        for cat, rows in data.items():
            for (src, nm, cult, zh) in rows:
                w.writerow([cat, src, nm, cult, zh])
    # MD 草案
    out_md = os.path.join(DOCS, '译名对照表.md')
    L = []
    L.append("# DA:TaW 译名对照表（草案）\n\n")
    L.append("生成规则：特例查表（龙腾官方/通行译名 + 通用标准译名）→ 音节规则音译 → 文化风格化（精灵柔美 / 矮人硬朗）。目标 2–4 字。\n")
    L.append(f"总计 **{sum(len(v) for v in data.values())}** 条。完整数据见 [`译名对照表.csv`](译名对照表.csv)。\n")
    L.append("\n## 一、龙腾本体 / 通用 特例表（请确认用字）\n\n")
    for k, v in OVERRIDES.items():
        L.append(f"- `{k}` → {v}\n")
    L.append("\n## 二、name_lists 各文化抽样（每文化男/女各前 12）\n")
    bycult = {}
    for (src, nm, cult, zh) in data['name_list']:
        bycult.setdefault(src, []).append((nm, zh))
    for cult in sorted(bycult):
        L.append(f"\n### {cult}\n")
        for nm, zh in bycult[cult][:24]:
            L.append(f"- `{nm}` → {zh}\n")
    L.append("\n## 三、家族名（dynasty）抽样（前 50）\n")
    for (src, nm, cult, zh) in data['dynasty'][:50]:
        L.append(f"- `{nm}` → {zh}\n")
    L.append("\n## 四、角色名（character）抽样（前 50）\n")
    for (src, nm, cult, zh) in data['character'][:50]:
        L.append(f"- `{nm}` → {zh}\n")
    open(out_md, 'w', encoding='utf-8').write(''.join(L))
    print(f"写入 {out_md} 与 {out_csv}")
    print(f"name_list={len(data['name_list'])} dynasty={len(data['dynasty'])} character={len(data['character'])}")


# ---------------- 子命令: apply (批量替换) ----------------
def cmd_apply():
    # A. dynasties yml (保留 UTF-8 BOM)
    for fn in os.listdir(HAN_DYN):
        if not fn.endswith('.yml'):
            continue
        path = os.path.join(HAN_DYN, fn)
        lines = open(path, encoding='utf-8-sig').read().split('\n')
        new = []
        for line in lines:
            m = re.match(r'^(\s*(?:dynn_)?[A-Za-z][\w\'’]*\s*:\s*\d*\s*")([^"]*)(".*)$', line)
            if m:
                km = re.match(r'\s*([A-Za-z][\w\'’]*)\s*:\s*\d*\s*"', m.group(1))
                key = km.group(1) if km else ''
                if key.startswith('dynnp_'):
                    new.append(line); continue
                base = m.group(2)
                k = key[5:] if key.startswith('dynn_') else key
                newval = transliterate(k, 'human', 6)
                new.append(m.group(1) + newval + m.group(3))
            else:
                new.append(line)
        open(path, 'w', encoding='utf-8-sig').writelines('\n'.join(new))
    # B. names yml (保留 UTF-8 BOM)
    for fn in os.listdir(HAN_NAMES):
        if not fn.endswith('.yml'):
            continue
        path = os.path.join(HAN_NAMES, fn)
        lines = open(path, encoding='utf-8-sig').read().split('\n')
        new = []
        for line in lines:
            m = re.match(r'^(\s*([A-Za-z][\w\'’]*)\s*:\s*\d*\s*")([^"]*)(".*)$', line)
            if m:
                key = m.group(2)
                newval = transliterate(key, 'human')
                new.append(m.group(1) + newval + m.group(4))
            else:
                new.append(line)
        open(path, 'w', encoding='utf-8-sig').writelines('\n'.join(new))
    # C. name_lists: 用原版英文名按位置替换
    for fn in sorted(os.listdir(HAN_NL)):
        if not fn.startswith('DATAW_') or not fn.endswith('.txt'):
            continue
        cult = CULTURE_MAP.get(fn[6:-4], 'human')
        opath = os.path.join(ORIG, fn)
        if not os.path.exists(opath):
            print("跳过(原版缺失):", fn); continue
        otxt = open(opath, encoding='utf-8-sig').read()
        htxt = open(os.path.join(HAN_NL, fn), encoding='utf-8').read()
        for block in ('male_names', 'female_names'):
            onames = [otxt[s:e] for (s, e) in grab_block_tokens_spans(otxt, block)]
            spans = grab_block_tokens_spans(htxt, block)
            if len(onames) != len(spans):
                print(f"  [警告] {fn}/{block} 数量不一致 原版={len(onames)} 汉化={len(spans)} 跳过")
                continue
            # 从后往前替换, 避免区间偏移
            arr = list(htxt)
            for (s, e), onm in zip(reversed(spans), reversed(onames)):
                zh = transliterate(onm, cult)
                arr[s:e] = list(zh)
            htxt = ''.join(arr)
        open(os.path.join(HAN_NL, fn), 'w', encoding='utf-8').write(htxt)
    print("apply 完成")


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'apply':
        cmd_apply()
    else:
        cmd_table()
