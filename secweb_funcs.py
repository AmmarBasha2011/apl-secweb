"""مولّد تلقائياً — مكتبة secweb لـ APL.

مكتبة Secweb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية Secweb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SECWEB_FUNCS = {
    "سيكويب_فهرس_سيك_ويب": "Secweb.index.SecWeb",
    "سيكويب_ميدليوار_ضبط_ميدليوار": "Secweb.middleware.SetMiddleware",
    "سيكويب_هيديرس_امسح_سيت_بيانات_امسح_سيت_بيانات": "Secweb.headers.clear_site_data.Clear_Site_Data",
    "سيكويب_هيديرس_ذاكرة_مؤقتة_كونترول_ذاكرة_مؤقتة_كونترول": "Secweb.headers.cache_control.Cache_Control",
    "سيكويب_هيديرس_ريفيرير_ريفيرير_بوليسي": "Secweb.headers.referrer.Referrer_Policy",
    "سيكويب_هيديرس_كس_X_XSS_بروتيكتيون": "Secweb.headers.xss.X_XSS_Protection",
    "سيكويب_هيديرس_كسب_كونتينت_سيكوريتي_بوليسي": "Secweb.headers.csp.Content_Security_Policy",
    "سيكويب_هيديرس_كسب_نونك_بروسيسور": "Secweb.headers.csp.Nonce_Processor",
    "سيكويب_هيديرس_كسدنس_X_DNS_بريفيتش_كونترول": "Secweb.headers.xdns.X_DNS_Prefetch_Control",
    "سيكويب_هيديرس_كسدو_X_دونلود_خيارات": "Secweb.headers.xdo.X_Download_Options",
    "سيكويب_هيديرس_كسفرام_X_فرام": "Secweb.headers.xframe.X_Frame",
    "سيكويب_هيديرس_كسكتو_X_كونتينت_نوع_خيارات": "Secweb.headers.xcto.X_Content_Type_Options",
    "سيكويب_هيديرس_كسكدب_X_بيرميتيد_كروس_دومين_بوليسيس": "Secweb.headers.xcdp.X_Permitted_Cross_Domain_Policies",
    "سيكويب_هيديرس_كوب_كروس_وريجين_وبينير_بوليسي": "Secweb.headers.coop.Cross_Origin_Opener_Policy",
    "سيكويب_هيديرس_كورب_كروس_وريجين_ريساورك_بوليسي": "Secweb.headers.corp.Cross_Origin_Resource_Policy",
    "سيكويب_هيديرس_كويب_كروس_وريجين_يمبيدير_بوليسي": "Secweb.headers.coep.Cross_Origin_Embedder_Policy",
    "سيكويب_هيديرس_هستس_HSTS": "Secweb.headers.hsts.HSTS",
    "سيكويب_هيديرس_هستس_وس_HSTS": "Secweb.headers.hsts.WsHSTS",
    "سيكويب_هيديرس_وك_وريجين_اجينت_كلوستير": "Secweb.headers.oac.Origin_Agent_Cluster",
}

SECWEB_CONSTS = {
    "سيكويب_فهرس_TYPE_تشيكينج": "Secweb.index.TYPE_CHECKING",
    "سيكويب_ميدليوار_TYPE_تشيكينج": "Secweb.middleware.TYPE_CHECKING",
    "سيكويب_هيديرس_امسح_سيت_بيانات_TYPE_تشيكينج": "Secweb.headers.clear_site_data.TYPE_CHECKING",
    "سيكويب_هيديرس_ذاكرة_مؤقتة_كونترول_TYPE_تشيكينج": "Secweb.headers.cache_control.TYPE_CHECKING",
    "سيكويب_هيديرس_ريفيرير_TYPE_تشيكينج": "Secweb.headers.referrer.TYPE_CHECKING",
    "سيكويب_هيديرس_كس_TYPE_تشيكينج": "Secweb.headers.xss.TYPE_CHECKING",
    "سيكويب_هيديرس_كسب_TYPE_تشيكينج": "Secweb.headers.csp.TYPE_CHECKING",
    "سيكويب_هيديرس_كسدنس_TYPE_تشيكينج": "Secweb.headers.xdns.TYPE_CHECKING",
    "سيكويب_هيديرس_كسدو_TYPE_تشيكينج": "Secweb.headers.xdo.TYPE_CHECKING",
    "سيكويب_هيديرس_كسفرام_TYPE_تشيكينج": "Secweb.headers.xframe.TYPE_CHECKING",
    "سيكويب_هيديرس_كسكتو_TYPE_تشيكينج": "Secweb.headers.xcto.TYPE_CHECKING",
    "سيكويب_هيديرس_كسكدب_TYPE_تشيكينج": "Secweb.headers.xcdp.TYPE_CHECKING",
    "سيكويب_هيديرس_كوب_TYPE_تشيكينج": "Secweb.headers.coop.TYPE_CHECKING",
    "سيكويب_هيديرس_كورب_TYPE_تشيكينج": "Secweb.headers.corp.TYPE_CHECKING",
    "سيكويب_هيديرس_كويب_TYPE_تشيكينج": "Secweb.headers.coep.TYPE_CHECKING",
    "سيكويب_هيديرس_هستس_TYPE_تشيكينج": "Secweb.headers.hsts.TYPE_CHECKING",
    "سيكويب_هيديرس_وك_TYPE_تشيكينج": "Secweb.headers.oac.TYPE_CHECKING",
}

IMPORT_MODULES = ['Secweb', 'Secweb.headers.cache_control', 'Secweb.headers.clear_site_data', 'Secweb.headers.coep', 'Secweb.headers.coop', 'Secweb.headers.corp', 'Secweb.headers.csp', 'Secweb.headers.hsts', 'Secweb.headers.oac', 'Secweb.headers.referrer', 'Secweb.headers.xcdp', 'Secweb.headers.xcto', 'Secweb.headers.xdns', 'Secweb.headers.xdo', 'Secweb.headers.xframe', 'Secweb.headers.xss', 'Secweb.index', 'Secweb.middleware']
IMPORT_CHECK = r"(?<![\w.])(?:Secweb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SECWEB_HELP = [
    "# secweb - مكتبة Secweb للغة APL",
]

_SECWEB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _secweb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SECWEB_CONSTS:
        return SECWEB_CONSTS[word]
    if word in SECWEB_FUNCS:
        return SECWEB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SECWEB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SECWEB_TOKEN.sub(_secweb_replace, text)
