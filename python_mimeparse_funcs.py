"""مولّد تلقائياً — مكتبة python_mimeparse لـ APL.

مكتبة mimeparse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mimeparse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_MIMEPARSE_FUNCS = {
    "ميميبارس_بارس_ميديا_مدى": "mimeparse.parse_media_range",
    "ميميبارس_بارس_ميم_نوع": "mimeparse.parse_mime_type",
    "ميميبارس_بيست_طابق": "mimeparse.best_match",
    "ميميبارس_كواليتي": "mimeparse.quality",
    "ميميبارس_كواليتي_اند_فيتنيس_بارسيد": "mimeparse.quality_and_fitness_parsed",
    "ميميبارس_كواليتي_بارسيد": "mimeparse.quality_parsed",
    "ميميبارس_ميم_نوع_بارس_استثناء": "mimeparse.MimeTypeParseException",
}

PYTHON_MIMEPARSE_CONSTS = {
}

IMPORT_MODULES = ['mimeparse']
IMPORT_CHECK = r"(?<![\w.])(?:mimeparse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_MIMEPARSE_HELP = [
    "# python_mimeparse - مكتبة mimeparse للغة APL",
]

_PYTHON_MIMEPARSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_mimeparse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_MIMEPARSE_CONSTS:
        return PYTHON_MIMEPARSE_CONSTS[word]
    if word in PYTHON_MIMEPARSE_FUNCS:
        return PYTHON_MIMEPARSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_MIMEPARSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_MIMEPARSE_TOKEN.sub(_python_mimeparse_replace, text)
