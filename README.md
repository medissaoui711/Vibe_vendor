# Vibe Vendor

## ما هو هذا القسم؟
Vibe Vendor هو curated repository وregistry منظم يجمع reusable assets لمشاريع AI-assisted software engineering، مثل Skills وAgents وCommands وMCP servers وHooks وPlugins وTemplates وSandboxes. الهدف هو اكتشاف هذه الأصول ومراجعة مصدرها ونسختها وترخيصها قبل إعادة استخدامها، وليس تقديم حزمة واحدة تُثبّت كل محتويات المستودع تلقائياً.

## ماذا يوجد فيه؟
- skills/ — مهارات وإرشادات متخصصة للتطوير والمراجعة والتحقق، ومنها Performance Engineering.
- agents/ — تعريفات الوكلاء والأدوار وملفات system prompts، ومنها Performance Engineer.
- commands/ — أوامر وإجراءات CLI/Agent قابلة لإعادة الاستخدام، ومنها Performance Audit.
- mcps/ — MCP servers وملفات إعدادها وRuntime sources ووثائق الاختبار.
- settings/ — ملفات configuration مرجعية للأدوات والمنصات.
- hooks/ — Hooks مرتبطة بأحداث دورة حياة الأدوات.
- mods/ — مساحة مخصصة لتطوير Mods داخلية مستقبلاً؛ وهي فارغة حالياً بشكل مقصود.
- loops/ — مراجع orchestration وhuman-in-the-loop والتنسيق المتوازي.
- templates/ — Starter templates وproject scaffolds.
- sandboxes/ — مراجع وأمثلة بيئات التنفيذ المعزولة.
- plugins/ — Plugins وملفات manifests والموارد التابعة لها.
- registry.json — سجل عناصر المستودع وبياناتها الوصفية.
- SOURCES.md — سجل المصادر والمسارات الأصلية والوجهات وملاحظات التراخيص.
- IMPORT_INTEGRITY_AUDIT.md — تقرير تدقيق سلامة الاستيراد.
- [PERFORMANCE_ENGINEERING_CAPABILITY.md](PERFORMANCE_ENGINEERING_CAPABILITY.md) — مواصفات قدرة هندسة الأداء، متطلباتها، حدودها، ومعايير قبولها.
- mcps/reference-servers/TEST_SCOPE.md — النطاق المحدد لاختبارات MCP smoke tests.
- mcps/reference-servers/TEST_RESULT.md — نتائج التشغيل الفعلية وسجل التشخيص والاختبار.

## ماذا لا نضع فيه؟
- لا نضع أسراراً أو API keys أو passwords أو tokens أو credentials.
- لا نضع ملفات منقولة دون تسجيل المصدر والنسخة والترخيص.
- لا نعدّل محتوى المصدر المنقول دون توثيق واضح يسمح به الترخيص وسياسة المستودع.
- لا نعتبر كل ملف في المستودع package مستقلة أو جاهزة للتثبيت المباشر.
- لا نضع بيانات عملاء أو بيانات شخصية أو ملفات بيئة تشغيل خاصة.
- لا نخلط الأصول الخارجية مع Mods الداخلية التي ستُبنى بموافقة مستقلة.

## كيف يُستعمل في الأوركسترا؟
يُستخدم المستودع عبر مراحل دورة العمل:
- DEFINE — اكتشاف نوع الأصل المطلوب وتحديد الغرض وحدود الاستخدام.
- PLAN — اختيار Skill أو Agent أو MCP أو Template مناسب، ومراجعة المصدر والنسخة والترخيص والاعتماديات.
- BUILD — جلب الأصل وتهيئته في مشروع العمل وفق تعليمات المصدر، دون نسخ أسرار أو منح صلاحيات غير لازمة.
- VERIFY — اختبار التشغيل والسلوك والاعتماديات ضمن نطاق آمن ومحدد.
- REVIEW — مراجعة الجودة والأمان والتوافق والترخيص قبل الاعتماد.
- SHIP — تضمين الأصل المعتمد في التسليم مع توثيق النسخة والإعدادات المطلوبة.

مثال: عندما يريد المستخدم بناء تطبيق Next.js مع اختبارات، تبحث الأوركسترا في templates/ عن القالب المناسب، وتراجع skills/ لمهارات TDD، ثم تتحقق من الإصدارات والاعتماديات قبل استخدام الأصول في المشروع.

## كيف أبحث فيه؟
1. ابدأ من المجلد المتخصص حسب نوع الأصل: skills/ أو agents/ أو mcps/ أو غيرها.
2. استخدم GitHub Code Search داخل المستودع للبحث عن اسم التقنية أو المهمة أو اسم الملف.
3. افتح README الخاص بالقسم ثم اقرأ الملف المرشح وتعليمات المصدر الأصلية.
4. راجع registry.json وSOURCES.md لمعرفة source-id وupstream repository والمسار الأصلي والنسخة والترخيص.
5. لا تعتمد على اسم الملف وحده؛ تحقق من compatibility وdependencies وpermissions قبل الاستخدام.

## كيف أثبّت منه؟
Vibe Vendor ليس installer موحداً؛ طريقة التثبيت تختلف حسب نوع الأصل والمنصة المستهدفة.
1. حدّد العنصر المطلوب وافتح تعليمات README أو INSTALL الموجودة معه إن وُجدت.
2. راجع الترخيص والنسخة والاعتماديات ومتطلبات المنصة.
3. نزّل أو انسخ المجلد/الملف المحدد فقط إلى المسار الذي تتطلبه الأداة المستهدفة؛ لا تثبّت المستودع كله عشوائياً.
4. اتبع أوامر التثبيت الرسمية للمصدر، وافحص الأوامر والصلاحيات قبل تشغيلها.
5. أدخل الأسرار عبر environment variables أو secret manager؛ لا تضعها في ملفات المستودع.
6. اختبر التثبيت في بيئة تطوير أو sandbox قبل استخدامه في مشروع فعلي.

للحصول على نسخة محلية من المستودع:
```bash
git clone https://github.com/medissaoui711/Vibe_vendor.git
cd Vibe_vendor
```

## كيف أضيف إليه؟
1. حدّد القسم الصحيح ونوع الأصل، وتأكد من عدم وجود نسخة مكررة.
2. افحص المصدر الأصلي وحدّد upstream URL والمسار الأصلي ونسخة المصدر أو commit SHA.
3. راجع الترخيص وحق إعادة التوزيع والتعديل، واحتفظ بنسخة الترخيص الأصلية.
4. أضف الملف أو المشروع داخل المجلد المناسب مع الحفاظ على محتوى المصدر المنقول.
5. سجّل كل ملف فعلي في registry.json وSOURCES.md، مع source-id والمسار الأصلي والوجهة والنسخة والترخيص.
6. احفظ الترخيص الأصلي في licenses/<source-id>/LICENSE.
7. أعد فحص تطابق شجرة الملفات الفعلية مع Registry وSources قبل اعتماد التغيير.

## المصادر والتراخيص
التراخيص الأصلية محفوظة في licenses/<source-id>/LICENSE، والسجل الكامل للمصادر والمسارات والنسخ والتراخيص موجود في registry.json وSOURCES.md. يجب مراجعة الترخيص الأصلي لكل أصل قبل استخدامه أو إعادة توزيعه.

## Automated Repository Validation
- `.github/workflows/validate-performance-engineering.yml` — pull-request and branch validation workflow for the Performance Engineering capability.
- `scripts/validate_performance_engineering.py` — dependency-free checks for required files, SKILL frontmatter, internal links, and exact Git Tree/Registry/Sources reconciliation.

## MCP Reference Server Testing
- [TEST_SCOPE.md](mcps/reference-servers/TEST_SCOPE.md) — نطاق الاختبار والعمليات المسموح بها وحدود السلامة.
- [TEST_RESULT.md](mcps/reference-servers/TEST_RESULT.md) — نتائج الاختبارات المسجلة والتشخيصات وحالة كل خادم.

