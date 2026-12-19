"""مولّد تلقائياً — مكتبة forecastio لـ APL.

مكتبة forecastio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية forecastio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FORECASTIO_FUNCS = {
    "فوركاست_آيو_ابي_جلب_فوريكاست": "forecastio.api.get_forecast",
    "فوركاست_آيو_ابي_حمّل_اسينك": "forecastio.api.load_async",
    "فوركاست_آيو_ابي_حمّل_فوريكاست": "forecastio.api.load_forecast",
    "فوركاست_آيو_ابي_مانوال": "forecastio.api.manual",
    "فوركاست_آيو_موديلس_اليرت": "forecastio.models.Alert",
    "فوركاست_آيو_موديلس_فوريكاست": "forecastio.models.Forecast",
    "فوركاست_آيو_موديلس_فوريكاست_اليرتس": "forecastio.models.Forecast.alerts",
    "فوركاست_آيو_موديلس_فوريكاست_حدّث": "forecastio.models.Forecast.update",
    "فوركاست_آيو_موديلس_فوريكاست_ديلي": "forecastio.models.Forecast.daily",
    "فوركاست_آيو_موديلس_فوريكاست_كورينتلي": "forecastio.models.Forecast.currently",
    "فوركاست_آيو_موديلس_فوريكاست_مينوتيلي": "forecastio.models.Forecast.minutely",
    "فوركاست_آيو_موديلس_فوريكاست_هاورلي": "forecastio.models.Forecast.hourly",
    "فوركاست_آيو_موديلس_فوريكاست_وفسيت": "forecastio.models.Forecast.offset",
    "فوركاست_آيو_موديلس_فوريكاستيو_بيانات_بلوك": "forecastio.models.ForecastioDataBlock",
    "فوركاست_آيو_موديلس_فوريكاستيو_بيانات_بوينت": "forecastio.models.ForecastioDataPoint",
    "فوركاست_آيو_وتيلس_بروبيرتي_ونافيلابل": "forecastio.utils.PropertyUnavailable",
    "فوركاست_آيو_وتيلس_ونيكود_ميكسين": "forecastio.utils.UnicodeMixin",
}

FORECASTIO_CONSTS = {
}

IMPORT_MODULES = ['forecastio', 'forecastio.api', 'forecastio.models', 'forecastio.utils']
IMPORT_CHECK = r"(?<![\w.])(?:forecastio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FORECASTIO_HELP = [
    "# forecastio - مكتبة forecastio للغة APL",
]

_FORECASTIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _forecastio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FORECASTIO_CONSTS:
        return FORECASTIO_CONSTS[word]
    if word in FORECASTIO_FUNCS:
        return FORECASTIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FORECASTIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FORECASTIO_TOKEN.sub(_forecastio_replace, text)
