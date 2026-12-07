# مكتبة upstash_ratelimit للغة APL

مكتبة upstash_ratelimit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `upstash_ratelimit`.

## التثبيت

```
عمار مكتبة تحميل upstash_ratelimit
```

أو من داخل مشروعك:

```apl
استورد upstash_ratelimit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `upstash_ratelimit`، فلازم تكون متسطبة:

```
pip install upstash-ratelimit
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 34، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وبستاش_راتيليميت_اسينسيو_راتيليميت_راتيليميت` | `upstash_ratelimit.asyncio.ratelimit.Ratelimit` | دالة |
| `وبستاش_راتيليميت_اسينسيو_راتيليميت_راتيليميت_بلوك_ونتيل_ريدي` | `upstash_ratelimit.asyncio.ratelimit.Ratelimit.block_until_ready` | دالة |
| `وبستاش_راتيليميت_اسينسيو_راتيليميت_راتيليميت_جلب_ريسيت` | `upstash_ratelimit.asyncio.ratelimit.Ratelimit.get_reset` | دالة |
| `وبستاش_راتيليميت_اسينسيو_راتيليميت_راتيليميت_جلب_ريمينينج` | `upstash_ratelimit.asyncio.ratelimit.Ratelimit.get_remaining` | دالة |
| `وبستاش_راتيليميت_اسينسيو_راتيليميت_راتيليميت_حد` | `upstash_ratelimit.asyncio.ratelimit.Ratelimit.limit` | دالة |
| `وبستاش_راتيليميت_راتيليميت_راتيليميت` | `upstash_ratelimit.ratelimit.Ratelimit` | دالة |
| `وبستاش_راتيليميت_راتيليميت_راتيليميت_بلوك_ونتيل_ريدي` | `upstash_ratelimit.ratelimit.Ratelimit.block_until_ready` | دالة |
| `وبستاش_راتيليميت_راتيليميت_راتيليميت_جلب_ريسيت` | `upstash_ratelimit.ratelimit.Ratelimit.get_reset` | دالة |
| `وبستاش_راتيليميت_راتيليميت_راتيليميت_جلب_ريمينينج` | `upstash_ratelimit.ratelimit.Ratelimit.get_remaining` | دالة |
| `وبستاش_راتيليميت_راتيليميت_راتيليميت_حد` | `upstash_ratelimit.ratelimit.Ratelimit.limit` | دالة |
| `وبستاش_راتيليميت_ليميتير_توكين_بوكيت` | `upstash_ratelimit.limiter.TokenBucket` | دالة |
| `وبستاش_راتيليميت_ليميتير_ثابت_نافذة` | `upstash_ratelimit.limiter.FixedWindow` | دالة |
| `وبستاش_راتيليميت_ليميتير_ريسبونس` | `upstash_ratelimit.limiter.Response` | دالة |
| `وبستاش_راتيليميت_ليميتير_ليميتير` | `upstash_ratelimit.limiter.Limiter` | دالة |
| `وبستاش_راتيليميت_ليميتير_ليميتير_جلب_ريسيت` | `upstash_ratelimit.limiter.Limiter.get_reset` | دالة |
| `وبستاش_راتيليميت_ليميتير_ليميتير_جلب_ريسيت_اسينك` | `upstash_ratelimit.limiter.Limiter.get_reset_async` | دالة |
| `وبستاش_راتيليميت_ليميتير_ليميتير_جلب_ريمينينج` | `upstash_ratelimit.limiter.Limiter.get_remaining` | دالة |
| `وبستاش_راتيليميت_ليميتير_ليميتير_جلب_ريمينينج_اسينك` | `upstash_ratelimit.limiter.Limiter.get_remaining_async` | دالة |
| `وبستاش_راتيليميت_ليميتير_ليميتير_حد` | `upstash_ratelimit.limiter.Limiter.limit` | دالة |
| `وبستاش_راتيليميت_ليميتير_ليميتير_حد_اسينك` | `upstash_ratelimit.limiter.Limiter.limit_async` | دالة |
| `وبستاش_راتيليميت_ليميتير_مجرد_ليميتير` | `upstash_ratelimit.limiter.AbstractLimiter` | دالة |
| `وبستاش_راتيليميت_ليميتير_مجرد_ليميتير_جلب_ريسيت` | `upstash_ratelimit.limiter.AbstractLimiter.get_reset` | دالة |
| `وبستاش_راتيليميت_ليميتير_مجرد_ليميتير_جلب_ريسيت_اسينك` | `upstash_ratelimit.limiter.AbstractLimiter.get_reset_async` | دالة |
| `وبستاش_راتيليميت_ليميتير_مجرد_ليميتير_جلب_ريمينينج` | `upstash_ratelimit.limiter.AbstractLimiter.get_remaining` | دالة |
| `وبستاش_راتيليميت_ليميتير_مجرد_ليميتير_جلب_ريمينينج_اسينك` | `upstash_ratelimit.limiter.AbstractLimiter.get_remaining_async` | دالة |
| `وبستاش_راتيليميت_ليميتير_مجرد_ليميتير_حد` | `upstash_ratelimit.limiter.AbstractLimiter.limit` | دالة |
| `وبستاش_راتيليميت_ليميتير_مجرد_ليميتير_حد_اسينك` | `upstash_ratelimit.limiter.AbstractLimiter.limit_async` | دالة |
| `وبستاش_راتيليميت_ليميتير_منزلق_نافذة` | `upstash_ratelimit.limiter.SlidingWindow` | دالة |
| `وبستاش_راتيليميت_وتيلس_إلى_مس` | `upstash_ratelimit.utils.to_ms` | دالة |
| `وبستاش_راتيليميت_وتيلس_س_إلى_مس` | `upstash_ratelimit.utils.s_to_ms` | دالة |
| `وبستاش_راتيليميت_وتيلس_مس_إلى_س` | `upstash_ratelimit.utils.ms_to_s` | دالة |
| `وبستاش_راتيليميت_وتيلس_ميرج_تيليميتري` | `upstash_ratelimit.utils.merge_telemetry` | دالة |
| `وبستاش_راتيليميت_وتيلس_نو_س` | `upstash_ratelimit.utils.now_s` | دالة |
| `وبستاش_راتيليميت_وتيلس_نو_مس` | `upstash_ratelimit.utils.now_ms` | دالة |
| `وبستاش_راتيليميت_ليميتير_توكين_بوكيت_سكريبت` | `upstash_ratelimit.limiter.TokenBucket.SCRIPT` | ثابت |
| `وبستاش_راتيليميت_ليميتير_ثابت_نافذة_سكريبت` | `upstash_ratelimit.limiter.FixedWindow.SCRIPT` | ثابت |
| `وبستاش_راتيليميت_ليميتير_منزلق_نافذة_سكريبت` | `upstash_ratelimit.limiter.SlidingWindow.SCRIPT` | ثابت |
