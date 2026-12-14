"""مولّد تلقائياً — مكتبة tcxparser لـ APL.

مكتبة tcxparser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tcxparser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TCXPARSER_FUNCS = {
    "تكسبارسير_تكسبارسير_TCX_بارسير": "tcxparser.tcxparser.TCXParser",
    "تكسبارسير_تكسبارسير_TCX_بارسير_التيتود_بوينتس": "tcxparser.tcxparser.TCXParser.altitude_points",
    "تكسبارسير_تكسبارسير_TCX_بارسير_بوسيتيون_قيم": "tcxparser.tcxparser.TCXParser.position_values",
    "تكسبارسير_تكسبارسير_TCX_بارسير_بوير_قيم": "tcxparser.tcxparser.TCXParser.power_values",
    "تكسبارسير_تكسبارسير_TCX_بارسير_ديستانك_قيم": "tcxparser.tcxparser.TCXParser.distance_values",
    "تكسبارسير_تكسبارسير_TCX_بارسير_ستيبس_قيم": "tcxparser.tcxparser.TCXParser.steps_values",
    "تكسبارسير_تكسبارسير_TCX_بارسير_كادينك_قيم": "tcxparser.tcxparser.TCXParser.cadence_values",
    "تكسبارسير_تكسبارسير_TCX_بارسير_هر_بيرسينت_ين_زونيس": "tcxparser.tcxparser.TCXParser.hr_percent_in_zones",
    "تكسبارسير_تكسبارسير_TCX_بارسير_هر_قيم": "tcxparser.tcxparser.TCXParser.hr_values",
    "تكسبارسير_تكسبارسير_TCX_بارسير_هر_وقت_ين_زونيس": "tcxparser.tcxparser.TCXParser.hr_time_in_zones",
    "تكسبارسير_تكسبارسير_TCX_بارسير_وقت_دوراتيونس": "tcxparser.tcxparser.TCXParser.time_durations",
    "تكسبارسير_تكسبارسير_TCX_بارسير_وقت_قيم": "tcxparser.tcxparser.TCXParser.time_values",
    "تكسبارسير_تكسبارسير_TCX_بارسير_وقت_وبجيكتس": "tcxparser.tcxparser.TCXParser.time_objects",
    "تكسبارسير_يكسيبتيونس_تكس_بارسير_استثناء": "tcxparser.exceptions.TcxParserException",
    "تكسبارسير_يكسيبتيونس_نو_هيرت_معدل_بيانات_خطأ": "tcxparser.exceptions.NoHeartRateDataError",
}

TCXPARSER_CONSTS = {
}

IMPORT_MODULES = ['tcxparser', 'tcxparser.exceptions', 'tcxparser.tcxparser']
IMPORT_CHECK = r"(?<![\w.])(?:tcxparser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TCXPARSER_HELP = [
    "# tcxparser - مكتبة tcxparser للغة APL",
]

_TCXPARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tcxparser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TCXPARSER_CONSTS:
        return TCXPARSER_CONSTS[word]
    if word in TCXPARSER_FUNCS:
        return TCXPARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TCXPARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TCXPARSER_TOKEN.sub(_tcxparser_replace, text)
