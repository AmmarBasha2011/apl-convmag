"""مولّد تلقائياً — مكتبة convmag لـ APL.

مكتبة convmag للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية convmag، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONVMAG_FUNCS = {
    "كونفماج_كلي_كلي": "convmag.cli.cli",
    "كونفماج_كونفماج_فونكتيونس_تيسلا_إلى_مو_B_بير_فو": "convmag.convmag_functions.Tesla_to_muB_per_fu",
    "كونفماج_كونفماج_فونكتيونس_كالكولات_ونيتسيل_فولوم": "convmag.convmag_functions.calculate_unitcell_volume",
    "كونفماج_كونفماج_فونكتيونس_كونفيرت_ونيت": "convmag.convmag_functions.convert_unit",
    "كونفماج_كونفماج_فونكتيونس_مو_B_بير_فو_إلى_تيسلا": "convmag.convmag_functions.muB_per_fu_to_Tesla",
}

CONVMAG_CONSTS = {
    "كونفماج_MU_0": "convmag.MU_0",
    "كونفماج_MU_B": "convmag.MU_B",
    "كونفماج_كونفماج_فونكتيونس_MU_0": "convmag.convmag_functions.MU_0",
    "كونفماج_كونفماج_فونكتيونس_MU_B": "convmag.convmag_functions.MU_B",
}

IMPORT_MODULES = ['convmag', 'convmag.cli', 'convmag.convmag_functions']
IMPORT_CHECK = r"(?<![\w.])(?:convmag)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONVMAG_HELP = [
    "# convmag - مكتبة convmag للغة APL",
]

_CONVMAG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _convmag_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONVMAG_CONSTS:
        return CONVMAG_CONSTS[word]
    if word in CONVMAG_FUNCS:
        return CONVMAG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONVMAG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONVMAG_TOKEN.sub(_convmag_replace, text)
