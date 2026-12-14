# Skills

## ما هو هذا القسم؟
يضم هذا القسم curated Skills وملفات إرشادات قابلة لإعادة الاستخدام، تساعد الوكلاء على تنفيذ مهام متخصصة بخطوات ومعايير واضحة. وجوده في Vibe Vendor يوفّر نقطة اكتشاف موحدة لمهارات التطوير والمراجعة والتحقق بدلاً من إعادة بناء تعليمات العمل لكل مشروع.

## ماذا يوجد فيه؟
- `agent-skills/` — مهارات Accessibility Engineering وCode Review and Quality وPerformance Engineering وSpec-Driven Development وTest-Driven Development.
- `agent-skills/performance-engineering/` — مهارة تدقيق وتحسين الأداء، مع مراجع القياس وقالب التقرير.
- `crewai/skills-concepts.mdx` — مرجع مفاهيمي حول Skills في CrewAI.
- `github-mcp-server/` — مهارتا Pull Request Code Review وRepository Health Review.
- `graphify/graphify/` — مهارة Graphify ومراجعها التشغيلية، بما فيها التحديث والاستعلام والتصدير والتكامل مع GitHub.
- `mattpocock-skills/` — مهارات Code Review وCodebase Design وTDD.
- `modelcontextprotocol-servers/issue-triage/` — مهارة فرز Issues.
- `obra-superpowers/` — مهارات Test-Driven Development وVerification Before Completion وWriting Plans.
- `strix/` — مهارات API Security Testing وOWASP Top 10 Testing.

## ماذا لا نضع فيه؟
- لا تضع Agent definitions أو Hooks أو Commands أو MCP server implementations لمجرد أنها تحتوي على تعليمات.
- لا تضع أسراراً أو Tokens أو بيانات اعتماد أو بيانات مستخدمين.
- لا تضع نسخاً مجهولة المصدر أو مواداً لا نملك حق إعادة توزيعها.
- لا تعدّل ملفات المصدر المنقولة لتغيير سلوكها أو إخفاء أصلها.

## كيف يُستعمل في الأوركسترا؟
يُستدعى هذا القسم أساساً في مراحل DEFINE وPLAN لتحديد منهجية المهمة، وفي BUILD وVERIFY لتطبيق إجراءات العمل والتحقق منها، وفي REVIEW لمراجعة الجودة.
مثال: عندما يريد المستخدم بناء ميزة وفق TDD، تسحب الأوركسترا `obra-superpowers/test-driven-development/SKILL.md` وتستخدم خطواتها كمرجع للتنفيذ والتحقق.

## كيف أضيف إليه ملفاً جديداً؟
1. حدّد Skill ذات صلة مباشرة بمهمة أو قدرة قابلة لإعادة الاستخدام.
2. افحص المصدر الأصلي وحدّد `source-id` والمسار الأصلي ونسخة المصدر أو commit SHA.
3. تحقّق من الترخيص وحق النسخ والتوزيع، واحتفظ بنسخة الترخيص الأصلية.
4. انقل الملف إلى مجلد واضح تحت `skills/` دون تغيير محتوى المصدر.
5. سجّل المصدر والوجهة والنسخة والترخيص في `registry.json` و`SOURCES.md`، واحفظ الترخيص في المسار المعتمد.
6. تحقّق من تطابق شجرة الملفات مع Registry وSources.

## المصادر والتراخيص
التراخيص الأصلية محفوظة في `licenses/<source-id>/LICENSE`، والسجل الكامل للمصادر والمسارات والنسخ والتراخيص موجود في `registry.json` و`SOURCES.md`. راجع الترخيص الأصلي قبل الاستخدام أو إعادة التوزيع.