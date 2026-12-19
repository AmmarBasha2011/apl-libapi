"""مولّد تلقائياً — مكتبة libapi لـ APL.

مكتبة libapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية libapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LIBAPI_FUNCS = {
    "ليب_إيه_بي_آي_جسونبوينتير_JSON_بوينتير": "libapi.jsonpointer.JSONPointer",
    "ليب_إيه_بي_آي_جسونبوينتير_JSON_بوينتير_جلب": "libapi.jsonpointer.JSONPointer.get",
    "ليب_إيه_بي_آي_جسونبوينتير_اربط_جسونبوينتير": "libapi.jsonpointer.join_jsonpointer",
    "ليب_إيه_بي_آي_جسونبوينتير_قسّم_جسونبوينتير": "libapi.jsonpointer.split_jsonpointer",
    "ليب_إيه_بي_آي_جسونبوينتير_ونيسكاب_جسونبوينتير": "libapi.jsonpointer.unescape_jsonpointer",
    "ليب_إيه_بي_آي_جسونبوينتير_يسكاب_جسونبوينتير": "libapi.jsonpointer.escape_jsonpointer",
    "ليب_إيه_بي_آي_وريتيمبلات_URI_تيمبلات": "libapi.uritemplate.URITemplate",
    "ليب_إيه_بي_آي_وريتيمبلات_URI_تيمبلات_يكسباند": "libapi.uritemplate.URITemplate.expand",
    "ليب_إيه_بي_آي_وريتيمبلات_بكت_ينكود": "libapi.uritemplate.pct_encode",
    "ليب_إيه_بي_آي_وريتيمبلات_فاريابل": "libapi.uritemplate.Variable",
}

LIBAPI_CONSTS = {
    "ليب_إيه_بي_آي_فيرسيون": "libapi.VERSION",
}

IMPORT_MODULES = ['libapi', 'libapi.jsonpointer', 'libapi.uritemplate']
IMPORT_CHECK = r"(?<![\w.])(?:libapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LIBAPI_HELP = [
    "# libapi - مكتبة libapi للغة APL",
]

_LIBAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _libapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LIBAPI_CONSTS:
        return LIBAPI_CONSTS[word]
    if word in LIBAPI_FUNCS:
        return LIBAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LIBAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LIBAPI_TOKEN.sub(_libapi_replace, text)
