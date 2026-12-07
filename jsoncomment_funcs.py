"""مولّد تلقائياً — مكتبة jsoncomment لـ APL.

مكتبة jsoncomment للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsoncomment، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONCOMMENT_FUNCS = {
    "جسونكومينت_غلاف_جينيريك_غلاف": "jsoncomment.wrapper.GenericWrapper",
    "جسونكومينت_كومينتس_جسون_كومينت": "jsoncomment.comments.JsonComment",
    "جسونكومينت_كومينتس_جسون_كومينت_حمّل": "jsoncomment.comments.JsonComment.load",
    "جسونكومينت_كومينتس_جسون_كومينت_دومبف": "jsoncomment.comments.JsonComment.dumpf",
    "جسونكومينت_كومينتس_جسون_كومينت_لودس": "jsoncomment.comments.JsonComment.loads",
    "جسونكومينت_كومينتس_جسون_كومينت_لودف": "jsoncomment.comments.JsonComment.loadf",
}

JSONCOMMENT_CONSTS = {
    "جسونكومينت_كومينتس_LONG_نص": "jsoncomment.comments.LONG_STRING",
    "جسونكومينت_كومينتس_مولتيلين_END": "jsoncomment.comments.MULTILINE_END",
    "جسونكومينت_كومينتس_مولتيلين_START": "jsoncomment.comments.MULTILINE_START",
}

IMPORT_MODULES = ['jsoncomment', 'jsoncomment.comments', 'jsoncomment.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:jsoncomment)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONCOMMENT_HELP = [
    "# jsoncomment - مكتبة jsoncomment للغة APL",
]

_JSONCOMMENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsoncomment_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONCOMMENT_CONSTS:
        return JSONCOMMENT_CONSTS[word]
    if word in JSONCOMMENT_FUNCS:
        return JSONCOMMENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONCOMMENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONCOMMENT_TOKEN.sub(_jsoncomment_replace, text)
