# Plugins

## ما هو هذا القسم؟
يحتوي هذا القسم على Plugins وحزم الامتداد التي تضيف تكاملاً أو قدرات إلى أدوات ومنصات الوكلاء. يوجد في Vibe Vendor لتجميع ملفات Plugin manifests والمهارات والموارد التابعة لها كوحدات قابلة للاكتشاف والمراجعة.

## ماذا يوجد فيه؟
- anthropic-official/discord/ — Plugin Discord، ويشمل README وplugin manifest ومهارتي Access وConfigure.
- ccplugins/agent-safety-preflight/ — ملفات Agent Safety Preflight وPlugin manifest.
- gptaku/core/ — Plugin gptaku core، ويشمل README وhooks configuration وplugin manifest ومهارة Setup.

## ماذا لا نضع فيه؟
- لا تضع مفاتيح API أو Tokens أو OAuth secrets أو بيانات اعتماد.
- لا تضع Plugin غير موثق المصدر أو الترخيص أو الاعتماديات.
- لا تضع ملفات منفردة لا تنتمي إلى Plugin أو Extension متكاملة.
- لا تفعّل Plugin تلقائياً لمجرد وجود ملفاته في المستودع.

## كيف يُستعمل في الأوركسترا؟
يُستخدم في PLAN لاختيار التكامل المطلوب، وفي BUILD لتثبيت أو ربط Plugin ضمن صلاحيات محددة، وفي VERIFY لاختبار manifest والوظائف والاعتماديات، وفي REVIEW لفحص الأذونات والبيانات التي يمكن الوصول إليها. يتطلب SHIP مراجعة الترخيص والأمان وتعليمات التثبيت.
مثال: عندما يريد المستخدم ربط Claude Code مع Discord، تسحب الأوركسترا anthropic-official/discord/ لمراجعة Plugin manifest ومهارات Access وConfigure قبل التثبيت.

## كيف أضيف إليه ملفاً جديداً؟
1. حدّد المنصة والقدرة التي يقدمها Plugin.
2. سجّل مستودع المصدر والمسار الأصلي ونسخة المصدر أو commit SHA.
3. افحص الترخيص والاعتماديات والأذونات والبيانات التي يصل إليها Plugin.
4. أضف Plugin في مجلد مستقل داخل plugins/ مع الحفاظ على محتوى المصدر المنقول.
5. وثّق طريقة التثبيت والتفعيل والتعطيل والإعداد الآمن دون تضمين أسرار.
6. حدّث registry.json وSOURCES.md واحفظ الترخيص الأصلي.

## المصادر والتراخيص
التراخيص الأصلية محفوظة في licenses/<source-id>/LICENSE، والسجل الكامل للمصادر والمسارات والنسخ والتراخيص موجود في registry.json وSOURCES.md. لا تثبّت أو تفعّل Plugin قبل مراجعة ترخيصه وصلاحياته.