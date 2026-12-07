"""مولّد تلقائياً — مكتبة globmatch لـ APL.

مكتبة globmatch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية globmatch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GLOBMATCH_FUNCS = {
    "جلوبماتش_باثوتيلس_يكسبلود_مسار": "globmatch.pathutils.explode_path",
    "جلوبماتش_باثوتيلس_يكسبلود_مسار_2": "globmatch.pathutils.iexplode_path",
    "جلوبماتش_ترجمة_اربط_ترانسلاتيد": "globmatch.translation.join_translated",
    "جلوبماتش_ترجمة_ترانسلات_جلوب": "globmatch.translation.translate_glob",
    "جلوبماتش_ترجمة_ترانسلات_جلوب_جزء": "globmatch.translation.translate_glob_part",
    "جلوبماتش_جلوب_طابق": "globmatch.glob_match",
}

GLOBMATCH_CONSTS = {
    "جلوبماتش_باثوتيلس_سيباراتورس": "globmatch.pathutils.SEPARATORS",
    "جلوبماتش_ترجمة_سيباراتورس": "globmatch.translation.SEPARATORS",
}

IMPORT_MODULES = ['globmatch', 'globmatch.pathutils', 'globmatch.translation']
IMPORT_CHECK = r"(?<![\w.])(?:globmatch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GLOBMATCH_HELP = [
    "# globmatch - مكتبة globmatch للغة APL",
]

_GLOBMATCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _globmatch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GLOBMATCH_CONSTS:
        return GLOBMATCH_CONSTS[word]
    if word in GLOBMATCH_FUNCS:
        return GLOBMATCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GLOBMATCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GLOBMATCH_TOKEN.sub(_globmatch_replace, text)
