"""مولّد تلقائياً — مكتبة upstash_ratelimit لـ APL.

مكتبة upstash_ratelimit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية upstash_ratelimit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UPSTASH_RATELIMIT_FUNCS = {
    "وبستاش_راتيليميت_اسينسيو_راتيليميت_راتيليميت": "upstash_ratelimit.asyncio.ratelimit.Ratelimit",
    "وبستاش_راتيليميت_اسينسيو_راتيليميت_راتيليميت_بلوك_ونتيل_ريدي": "upstash_ratelimit.asyncio.ratelimit.Ratelimit.block_until_ready",
    "وبستاش_راتيليميت_اسينسيو_راتيليميت_راتيليميت_جلب_ريسيت": "upstash_ratelimit.asyncio.ratelimit.Ratelimit.get_reset",
    "وبستاش_راتيليميت_اسينسيو_راتيليميت_راتيليميت_جلب_ريمينينج": "upstash_ratelimit.asyncio.ratelimit.Ratelimit.get_remaining",
    "وبستاش_راتيليميت_اسينسيو_راتيليميت_راتيليميت_حد": "upstash_ratelimit.asyncio.ratelimit.Ratelimit.limit",
    "وبستاش_راتيليميت_راتيليميت_راتيليميت": "upstash_ratelimit.ratelimit.Ratelimit",
    "وبستاش_راتيليميت_راتيليميت_راتيليميت_بلوك_ونتيل_ريدي": "upstash_ratelimit.ratelimit.Ratelimit.block_until_ready",
    "وبستاش_راتيليميت_راتيليميت_راتيليميت_جلب_ريسيت": "upstash_ratelimit.ratelimit.Ratelimit.get_reset",
    "وبستاش_راتيليميت_راتيليميت_راتيليميت_جلب_ريمينينج": "upstash_ratelimit.ratelimit.Ratelimit.get_remaining",
    "وبستاش_راتيليميت_راتيليميت_راتيليميت_حد": "upstash_ratelimit.ratelimit.Ratelimit.limit",
    "وبستاش_راتيليميت_ليميتير_توكين_بوكيت": "upstash_ratelimit.limiter.TokenBucket",
    "وبستاش_راتيليميت_ليميتير_ثابت_نافذة": "upstash_ratelimit.limiter.FixedWindow",
    "وبستاش_راتيليميت_ليميتير_ريسبونس": "upstash_ratelimit.limiter.Response",
    "وبستاش_راتيليميت_ليميتير_ليميتير": "upstash_ratelimit.limiter.Limiter",
    "وبستاش_راتيليميت_ليميتير_ليميتير_جلب_ريسيت": "upstash_ratelimit.limiter.Limiter.get_reset",
    "وبستاش_راتيليميت_ليميتير_ليميتير_جلب_ريسيت_اسينك": "upstash_ratelimit.limiter.Limiter.get_reset_async",
    "وبستاش_راتيليميت_ليميتير_ليميتير_جلب_ريمينينج": "upstash_ratelimit.limiter.Limiter.get_remaining",
    "وبستاش_راتيليميت_ليميتير_ليميتير_جلب_ريمينينج_اسينك": "upstash_ratelimit.limiter.Limiter.get_remaining_async",
    "وبستاش_راتيليميت_ليميتير_ليميتير_حد": "upstash_ratelimit.limiter.Limiter.limit",
    "وبستاش_راتيليميت_ليميتير_ليميتير_حد_اسينك": "upstash_ratelimit.limiter.Limiter.limit_async",
    "وبستاش_راتيليميت_ليميتير_مجرد_ليميتير": "upstash_ratelimit.limiter.AbstractLimiter",
    "وبستاش_راتيليميت_ليميتير_مجرد_ليميتير_جلب_ريسيت": "upstash_ratelimit.limiter.AbstractLimiter.get_reset",
    "وبستاش_راتيليميت_ليميتير_مجرد_ليميتير_جلب_ريسيت_اسينك": "upstash_ratelimit.limiter.AbstractLimiter.get_reset_async",
    "وبستاش_راتيليميت_ليميتير_مجرد_ليميتير_جلب_ريمينينج": "upstash_ratelimit.limiter.AbstractLimiter.get_remaining",
    "وبستاش_راتيليميت_ليميتير_مجرد_ليميتير_جلب_ريمينينج_اسينك": "upstash_ratelimit.limiter.AbstractLimiter.get_remaining_async",
    "وبستاش_راتيليميت_ليميتير_مجرد_ليميتير_حد": "upstash_ratelimit.limiter.AbstractLimiter.limit",
    "وبستاش_راتيليميت_ليميتير_مجرد_ليميتير_حد_اسينك": "upstash_ratelimit.limiter.AbstractLimiter.limit_async",
    "وبستاش_راتيليميت_ليميتير_منزلق_نافذة": "upstash_ratelimit.limiter.SlidingWindow",
    "وبستاش_راتيليميت_وتيلس_إلى_مس": "upstash_ratelimit.utils.to_ms",
    "وبستاش_راتيليميت_وتيلس_س_إلى_مس": "upstash_ratelimit.utils.s_to_ms",
    "وبستاش_راتيليميت_وتيلس_مس_إلى_س": "upstash_ratelimit.utils.ms_to_s",
    "وبستاش_راتيليميت_وتيلس_ميرج_تيليميتري": "upstash_ratelimit.utils.merge_telemetry",
    "وبستاش_راتيليميت_وتيلس_نو_س": "upstash_ratelimit.utils.now_s",
    "وبستاش_راتيليميت_وتيلس_نو_مس": "upstash_ratelimit.utils.now_ms",
}

UPSTASH_RATELIMIT_CONSTS = {
    "وبستاش_راتيليميت_ليميتير_توكين_بوكيت_سكريبت": "upstash_ratelimit.limiter.TokenBucket.SCRIPT",
    "وبستاش_راتيليميت_ليميتير_ثابت_نافذة_سكريبت": "upstash_ratelimit.limiter.FixedWindow.SCRIPT",
    "وبستاش_راتيليميت_ليميتير_منزلق_نافذة_سكريبت": "upstash_ratelimit.limiter.SlidingWindow.SCRIPT",
}

IMPORT_MODULES = ['upstash_ratelimit', 'upstash_ratelimit.asyncio.ratelimit', 'upstash_ratelimit.limiter', 'upstash_ratelimit.ratelimit', 'upstash_ratelimit.utils']
IMPORT_CHECK = r"(?<![\w.])(?:upstash_ratelimit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UPSTASH_RATELIMIT_HELP = [
    "# upstash_ratelimit - مكتبة upstash_ratelimit للغة APL",
]

_UPSTASH_RATELIMIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _upstash_ratelimit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UPSTASH_RATELIMIT_CONSTS:
        return UPSTASH_RATELIMIT_CONSTS[word]
    if word in UPSTASH_RATELIMIT_FUNCS:
        return UPSTASH_RATELIMIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UPSTASH_RATELIMIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UPSTASH_RATELIMIT_TOKEN.sub(_upstash_ratelimit_replace, text)
