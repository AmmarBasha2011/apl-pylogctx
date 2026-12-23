"""مولّد تلقائياً — مكتبة pylogctx لـ APL.

مكتبة pylogctx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pylogctx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYLOGCTX_FUNCS = {
    "مكتبة_دجانجو_اوتير_ميدليوار": "pylogctx.django.OuterMiddleware",
    "مكتبة_دجانجو_اوتير_ميدليوار_بروسيس_استثناء": "pylogctx.django.OuterMiddleware.process_exception",
    "مكتبة_دجانجو_اوتير_ميدليوار_بروسيس_ريسبونس": "pylogctx.django.OuterMiddleware.process_response",
    "مكتبة_دجانجو_اوتير_ميدليوار_بروسيس_ريكويست": "pylogctx.django.OuterMiddleware.process_request",
    "مكتبة_دجانجو_يكستراكت_ريكويست_كونتيكست_ميدليوار": "pylogctx.django.ExtractRequestContextMiddleware",
    "مكتبة_دجانجو_يكستراكت_ريكويست_كونتيكست_ميدليوار_بروسيس_ريكويست": "pylogctx.django.ExtractRequestContextMiddleware.process_request",
    "مكتبة_سيليري_تسجيل_تاسك": "pylogctx.celery.LoggingTask",
    "مكتبة_سيليري_تسجيل_تاسك_بعد_استدعاء": "pylogctx.celery.LoggingTask.after_call",
    "مكتبة_سيليري_تسجيل_تاسك_قبل_استدعاء": "pylogctx.celery.LoggingTask.before_call",
    "مكتبة_كور_أضف_كونتيكست_صفّي": "pylogctx.core.AddContextFilter",
    "مكتبة_كور_أضف_كونتيكست_صفّي_صفّي": "pylogctx.core.AddContextFilter.filter",
    "مكتبة_كور_أضف_كونتيكست_فورماتير": "pylogctx.core.AddContextFormatter",
    "مكتبة_كور_أضف_كونتيكست_فورماتير_فورمات": "pylogctx.core.AddContextFormatter.format",
    "مكتبة_كور_ادابت": "pylogctx.core.adapt",
    "مكتبة_كور_ادابتير_نوت_فاوند": "pylogctx.core.AdapterNotFound",
    "مكتبة_كور_حدّث_كونتيكست_ماناجير": "pylogctx.core.UpdateContextManager",
    "مكتبة_كور_حدّث_واحد_كونتيكست_ماناجير": "pylogctx.core.UpdateOneContextManager",
    "مكتبة_كور_سجل_ادابتير": "pylogctx.core.log_adapter",
    "مكتبة_كور_كسول_اكسيسور": "pylogctx.core.LazyAccessor",
    "مكتبة_كور_كسول_اكسيسور_جلب": "pylogctx.core.LazyAccessor.get",
    "مكتبة_كور_كونتيكست": "pylogctx.core.Context",
    "مكتبة_كور_كونتيكست_احذف": "pylogctx.core.Context.remove",
    "مكتبة_كور_كونتيكست_احذف_كثير": "pylogctx.core.Context.remove_many",
    "مكتبة_كور_كونتيكست_اس_قاموس": "pylogctx.core.Context.as_dict",
    "مكتبة_كور_كونتيكست_امسح": "pylogctx.core.Context.clear",
    "مكتبة_كور_كونتيكست_حدّث": "pylogctx.core.Context.update",
    "مكتبة_كور_كونتيكست_حدّث_واحد": "pylogctx.core.Context.update_one",
    "مكتبة_كور_كونتيكست_عناصر": "pylogctx.core.Context.items",
    "مكتبة_كور_كونتيكست_كم_حدّث_واحد": "pylogctx.core.Context.cm_update_one",
    "مكتبة_كور_يكسك_معلومات_صفّي": "pylogctx.core.ExcInfoFilter",
    "مكتبة_كور_يكسك_معلومات_صفّي_صفّي": "pylogctx.core.ExcInfoFilter.filter",
    "مكتبة_كومبات_جيتارجسبيك": "pylogctx.compat.getargspec",
    "مكتبة_هيلبيرس_ديبوبدات": "pylogctx.helpers.deepupdate",
}

PYLOGCTX_CONSTS = {
}

IMPORT_MODULES = ['pylogctx', 'pylogctx.celery', 'pylogctx.compat', 'pylogctx.core', 'pylogctx.django', 'pylogctx.helpers']
IMPORT_CHECK = r"(?<![\w.])(?:pylogctx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYLOGCTX_HELP = [
    "# pylogctx - مكتبة pylogctx للغة APL",
]

_PYLOGCTX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pylogctx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYLOGCTX_CONSTS:
        return PYLOGCTX_CONSTS[word]
    if word in PYLOGCTX_FUNCS:
        return PYLOGCTX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYLOGCTX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYLOGCTX_TOKEN.sub(_pylogctx_replace, text)
