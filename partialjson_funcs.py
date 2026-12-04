"""مولّد تلقائياً — مكتبة partialjson لـ APL.

مكتبة partialjson للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية partialjson، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PARTIALJSON_FUNCS = {
    "بارتيالجسون_جسون_5_بارسير_إنشاء_جسون_5_بارسير": "partialjson.json5_parser.create_json5_parser",
    "بارتيالجسون_جسون_بارسير_JSON_بارسير": "partialjson.json_parser.JSONParser",
    "بارتيالجسون_جسون_بارسير_JSON_بارسير_بارس": "partialjson.json_parser.JSONParser.parse",
    "بارتيالجسون_جسون_بارسير_JSON_بارسير_بارس_أي": "partialjson.json_parser.JSONParser.parse_any",
    "بارتيالجسون_جسون_بارسير_إنشاء_جسون_بارسير": "partialjson.json_parser.create_json_parser",
}

PARTIALJSON_CONSTS = {
    "بارتيالجسون_PYPI_سيمبل_يندبوينت": "partialjson.PYPI_SIMPLE_ENDPOINT",
}

IMPORT_MODULES = ['partialjson', 'partialjson.json5_parser', 'partialjson.json_parser']
IMPORT_CHECK = r"(?<![\w.])(?:partialjson)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PARTIALJSON_HELP = [
    "# partialjson - مكتبة partialjson للغة APL",
]

_PARTIALJSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _partialjson_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PARTIALJSON_CONSTS:
        return PARTIALJSON_CONSTS[word]
    if word in PARTIALJSON_FUNCS:
        return PARTIALJSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PARTIALJSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PARTIALJSON_TOKEN.sub(_partialjson_replace, text)
