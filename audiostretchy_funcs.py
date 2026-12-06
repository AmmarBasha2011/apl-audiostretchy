"""مولّد تلقائياً — مكتبة audiostretchy لـ APL.

مكتبة audiostretchy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية audiostretchy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AUDIOSTRETCHY_FUNCS = {
    "اوديوستريتشي_ك_ينتيرفاك_بويلد_اوديو_ستريتش_بويلدير": "audiostretchy.c_interface.build.AudioStretchBuilder",
    "اوديوستريتشي_ك_ينتيرفاك_بويلد_اوديو_ستريتش_بويلدير_كلين": "audiostretchy.c_interface.build.AudioStretchBuilder.clean",
    "اوديوستريتشي_ك_ينتيرفاك_بويلد_اوديو_ستريتش_بويلدير_كومبيل_ليبراري": "audiostretchy.c_interface.build.AudioStretchBuilder.compile_library",
    "اوديوستريتشي_ك_ينتيرفاك_غلاف_TDHS_اوديو_ستريتش": "audiostretchy.c_interface.wrapper.TDHSAudioStretch",
    "اوديوستريتشي_ك_ينتيرفاك_غلاف_TDHS_اوديو_ستريتش_اوتبوت_كاباسيتي": "audiostretchy.c_interface.wrapper.TDHSAudioStretch.output_capacity",
    "اوديوستريتشي_ك_ينتيرفاك_غلاف_TDHS_اوديو_ستريتش_بروسيس_سامبليس": "audiostretchy.c_interface.wrapper.TDHSAudioStretch.process_samples",
    "اوديوستريتشي_ك_ينتيرفاك_غلاف_TDHS_اوديو_ستريتش_دينيت": "audiostretchy.c_interface.wrapper.TDHSAudioStretch.deinit",
    "اوديوستريتشي_ك_ينتيرفاك_غلاف_TDHS_اوديو_ستريتش_ريسيت": "audiostretchy.c_interface.wrapper.TDHSAudioStretch.reset",
    "اوديوستريتشي_ك_ينتيرفاك_غلاف_TDHS_اوديو_ستريتش_فلوش": "audiostretchy.c_interface.wrapper.TDHSAudioStretch.flush",
    "اوديوستريتشي_كور_اوديو_ستريتش": "audiostretchy.core.AudioStretch",
    "اوديوستريتشي_كور_اوديو_ستريتش_افتح": "audiostretchy.core.AudioStretch.open",
    "اوديوستريتشي_كور_اوديو_ستريتش_ريسامبل": "audiostretchy.core.AudioStretch.resample",
    "اوديوستريتشي_كور_اوديو_ستريتش_ساف": "audiostretchy.core.AudioStretch.save",
    "اوديوستريتشي_كور_اوديو_ستريتش_ستريتش": "audiostretchy.core.AudioStretch.stretch",
    "اوديوستريتشي_كور_ستريتش_اوديو": "audiostretchy.core.stretch_audio",
}

AUDIOSTRETCHY_CONSTS = {
    "اوديوستريتشي_ك_ينتيرفاك_غلاف_TDHS_اوديو_ستريتش_ستريتش_DUAL_FLAG": "audiostretchy.c_interface.wrapper.TDHSAudioStretch.STRETCH_DUAL_FLAG",
    "اوديوستريتشي_ك_ينتيرفاك_غلاف_TDHS_اوديو_ستريتش_ستريتش_FAST_FLAG": "audiostretchy.c_interface.wrapper.TDHSAudioStretch.STRETCH_FAST_FLAG",
}

IMPORT_MODULES = ['audiostretchy', 'audiostretchy.c_interface.build', 'audiostretchy.c_interface.wrapper', 'audiostretchy.core']
IMPORT_CHECK = r"(?<![\w.])(?:audiostretchy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AUDIOSTRETCHY_HELP = [
    "# audiostretchy - مكتبة audiostretchy للغة APL",
]

_AUDIOSTRETCHY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _audiostretchy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AUDIOSTRETCHY_CONSTS:
        return AUDIOSTRETCHY_CONSTS[word]
    if word in AUDIOSTRETCHY_FUNCS:
        return AUDIOSTRETCHY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AUDIOSTRETCHY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AUDIOSTRETCHY_TOKEN.sub(_audiostretchy_replace, text)
