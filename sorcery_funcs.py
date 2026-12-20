"""مولّد تلقائياً — مكتبة sorcery لـ APL.

مكتبة sorcery للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sorcery، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SORCERY_FUNCS = {
    "سورسري_سبيلس_تيمير_ويث_يكسك": "sorcery.spells.TimerWithExc",
    "سورسري_سبيلس_تيمير_ويث_يكسك_تيميت": "sorcery.spells.TimerWithExc.timeit",
    "سورسري_سبيلس_ماجيك_كوارجس": "sorcery.spells.magic_kwargs",
    "سورسري_كور_سبيل": "sorcery.core.Spell",
    "سورسري_كور_سبيل_عند": "sorcery.core.Spell.at",
    "سورسري_كور_فرام_معلومات": "sorcery.core.FrameInfo",
    "سورسري_كور_فرام_معلومات_اسيجنيد_ناميس": "sorcery.core.FrameInfo.assigned_names",
    "سورسري_كور_فرام_معلومات_جلب_ساورك": "sorcery.core.FrameInfo.get_source",
    "سورسري_كور_نو_سبيلس": "sorcery.core.no_spells",
    "سورسري_كور_نود_اسم": "sorcery.core.node_name",
    "سورسري_كور_نود_ناميس": "sorcery.core.node_names",
}

SORCERY_CONSTS = {
    "سورسري_سبيلس_PYPY": "sorcery.spells.PYPY",
    "سورسري_كور_NAMED_EXPR_سوبورت": "sorcery.core.NAMED_EXPR_SUPPORT",
}

IMPORT_MODULES = ['sorcery', 'sorcery.core', 'sorcery.spells']
IMPORT_CHECK = r"(?<![\w.])(?:sorcery)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SORCERY_HELP = [
    "# sorcery - مكتبة sorcery للغة APL",
]

_SORCERY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sorcery_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SORCERY_CONSTS:
        return SORCERY_CONSTS[word]
    if word in SORCERY_FUNCS:
        return SORCERY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SORCERY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SORCERY_TOKEN.sub(_sorcery_replace, text)
