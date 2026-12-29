Last updated: 2026-12-05

# مكتبة secweb للغة APL

مكتبة Secweb للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `Secweb`.

## التثبيت

```
عمار مكتبة تحميل secweb
```

أو من داخل مشروعك:

```apl
استورد Secweb
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `Secweb`، فلازم تكون متسطبة:

```
pip install Secweb
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 19، الثوابت: 17).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيكويب_فهرس_سيك_ويب` | `Secweb.index.SecWeb` | دالة |
| `سيكويب_ميدليوار_ضبط_ميدليوار` | `Secweb.middleware.SetMiddleware` | دالة |
| `سيكويب_هيديرس_امسح_سيت_بيانات_امسح_سيت_بيانات` | `Secweb.headers.clear_site_data.Clear_Site_Data` | دالة |
| `سيكويب_هيديرس_ذاكرة_مؤقتة_كونترول_ذاكرة_مؤقتة_كونترول` | `Secweb.headers.cache_control.Cache_Control` | دالة |
| `سيكويب_هيديرس_ريفيرير_ريفيرير_بوليسي` | `Secweb.headers.referrer.Referrer_Policy` | دالة |
| `سيكويب_هيديرس_كس_X_XSS_بروتيكتيون` | `Secweb.headers.xss.X_XSS_Protection` | دالة |
| `سيكويب_هيديرس_كسب_كونتينت_سيكوريتي_بوليسي` | `Secweb.headers.csp.Content_Security_Policy` | دالة |
| `سيكويب_هيديرس_كسب_نونك_بروسيسور` | `Secweb.headers.csp.Nonce_Processor` | دالة |
| `سيكويب_هيديرس_كسدنس_X_DNS_بريفيتش_كونترول` | `Secweb.headers.xdns.X_DNS_Prefetch_Control` | دالة |
| `سيكويب_هيديرس_كسدو_X_دونلود_خيارات` | `Secweb.headers.xdo.X_Download_Options` | دالة |
| `سيكويب_هيديرس_كسفرام_X_فرام` | `Secweb.headers.xframe.X_Frame` | دالة |
| `سيكويب_هيديرس_كسكتو_X_كونتينت_نوع_خيارات` | `Secweb.headers.xcto.X_Content_Type_Options` | دالة |
| `سيكويب_هيديرس_كسكدب_X_بيرميتيد_كروس_دومين_بوليسيس` | `Secweb.headers.xcdp.X_Permitted_Cross_Domain_Policies` | دالة |
| `سيكويب_هيديرس_كوب_كروس_وريجين_وبينير_بوليسي` | `Secweb.headers.coop.Cross_Origin_Opener_Policy` | دالة |
| `سيكويب_هيديرس_كورب_كروس_وريجين_ريساورك_بوليسي` | `Secweb.headers.corp.Cross_Origin_Resource_Policy` | دالة |
| `سيكويب_هيديرس_كويب_كروس_وريجين_يمبيدير_بوليسي` | `Secweb.headers.coep.Cross_Origin_Embedder_Policy` | دالة |
| `سيكويب_هيديرس_هستس_HSTS` | `Secweb.headers.hsts.HSTS` | دالة |
| `سيكويب_هيديرس_هستس_وس_HSTS` | `Secweb.headers.hsts.WsHSTS` | دالة |
| `سيكويب_هيديرس_وك_وريجين_اجينت_كلوستير` | `Secweb.headers.oac.Origin_Agent_Cluster` | دالة |
| `سيكويب_فهرس_TYPE_تشيكينج` | `Secweb.index.TYPE_CHECKING` | ثابت |
| `سيكويب_ميدليوار_TYPE_تشيكينج` | `Secweb.middleware.TYPE_CHECKING` | ثابت |
| `سيكويب_هيديرس_امسح_سيت_بيانات_TYPE_تشيكينج` | `Secweb.headers.clear_site_data.TYPE_CHECKING` | ثابت |
| `سيكويب_هيديرس_ذاكرة_مؤقتة_كونترول_TYPE_تشيكينج` | `Secweb.headers.cache_control.TYPE_CHECKING` | ثابت |
| `سيكويب_هيديرس_ريفيرير_TYPE_تشيكينج` | `Secweb.headers.referrer.TYPE_CHECKING` | ثابت |
| `سيكويب_هيديرس_كس_TYPE_تشيكينج` | `Secweb.headers.xss.TYPE_CHECKING` | ثابت |
| `سيكويب_هيديرس_كسب_TYPE_تشيكينج` | `Secweb.headers.csp.TYPE_CHECKING` | ثابت |
| `سيكويب_هيديرس_كسدنس_TYPE_تشيكينج` | `Secweb.headers.xdns.TYPE_CHECKING` | ثابت |
| `سيكويب_هيديرس_كسدو_TYPE_تشيكينج` | `Secweb.headers.xdo.TYPE_CHECKING` | ثابت |
| `سيكويب_هيديرس_كسفرام_TYPE_تشيكينج` | `Secweb.headers.xframe.TYPE_CHECKING` | ثابت |
| `سيكويب_هيديرس_كسكتو_TYPE_تشيكينج` | `Secweb.headers.xcto.TYPE_CHECKING` | ثابت |
| `سيكويب_هيديرس_كسكدب_TYPE_تشيكينج` | `Secweb.headers.xcdp.TYPE_CHECKING` | ثابت |
| `سيكويب_هيديرس_كوب_TYPE_تشيكينج` | `Secweb.headers.coop.TYPE_CHECKING` | ثابت |
| `سيكويب_هيديرس_كورب_TYPE_تشيكينج` | `Secweb.headers.corp.TYPE_CHECKING` | ثابت |
| `سيكويب_هيديرس_كويب_TYPE_تشيكينج` | `Secweb.headers.coep.TYPE_CHECKING` | ثابت |
| `سيكويب_هيديرس_هستس_TYPE_تشيكينج` | `Secweb.headers.hsts.TYPE_CHECKING` | ثابت |
| `سيكويب_هيديرس_وك_TYPE_تشيكينج` | `Secweb.headers.oac.TYPE_CHECKING` | ثابت |
