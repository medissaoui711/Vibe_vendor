# Agents

## ما هو هذا القسم؟
يحتوي هذا القسم على Agent definitions وملفات system prompts والأدوار المتخصصة التي تصف مسؤوليات الوكلاء وحدود عملهم. يوجد في Vibe Vendor لتجميع نماذج الوكلاء القابلة لإعادة الاستخدام وفصل تعريف الوكيل عن المهارات والأدوات التي قد يستدعيها.

## ماذا يوجد فيه؟
- `performance-engineer.md` — وكيل هندسة الأداء المسؤول عن التشخيص، ترتيب الأولويات، تنسيق المختصين، والتحقق من التحسينات.
- `addyosmani-agent-skills/agents/` — تعريفات Code Reviewer وSecurity Auditor.
- `centminmod-claude-setup/ux-design-expert.md` — تعريف وكيل خبير UX Design.
- `crewai/agents-concepts.mdx` — مرجع مفاهيمي لوكلاء CrewAI.
- `davila7-claude-code-templates/build-checker.md` — تعريف Build Checker.
- `feiskyer-claude-code-settings/pr-reviewer.md` — تعريف PR Reviewer.
- `strix/` — ملفات Strix agent، وتشمل README وsystem prompt بصيغة Jinja.
- `voltagent-subagents/` — Agent Organizer وMulti-Agent Coordinator.
- `wshobson-agents/` — Backend Architect وSecurity Auditor وTest Automator.

## ماذا لا نضع فيه؟
- لا تضع Skills مستقلة أو Commands أو Hooks أو Plugins أو MCP server source code.
- لا تضع بيانات اعتماد أو مفاتيح API أو system prompts سرية تخص خدمات لا نملكها.
- لا تضع تعريفات وكلاء بلا مصدر أو ترخيص أو حدود صلاحيات واضحة.
- لا تضع Agent prompts على أنها كود منفذ أو ضمانات أمنية.

## كيف يُستعمل في الأوركسترا؟
تُستخدم تعريفات هذا القسم في DEFINE لتحديد الأدوار والمسؤوليات، وفي PLAN لتوزيع العمل، وفي BUILD لتنشيط الوكيل المناسب، وفي VERIFY وREVIEW لتحديد ما يجب على كل دور إثباته.
مثال: عندما يريد المستخدم مراجعة أمان API، تسحب الأوركسترا `wshobson-agents/security-auditor.md` كتعريف دور للمراجعة، ثم تربطه بالمهارات والأدوات المصرح بها.

## كيف أضيف إليه ملفاً جديداً؟
1. اختر تعريف Agent مستقلّاً وواضح المسؤوليات.
2. سجّل اسم المصدر والمستودع والمسار الأصلي ونسخة المصدر أو commit SHA.
3. افحص الترخيص، وحدد هل يسمح بإعادة التوزيع والتعديل.
4. أضف الملف تحت مجلد المصدر المناسب في `agents/` مع الحفاظ على المحتوى الأصلي.
5. وثّق صلاحيات الوكيل وحدود الوصول وأي اعتماديات لازمة في بياناته الوصفية أو ملف مرافق موجود ضمن المصدر.
6. حدّث `registry.json` و`SOURCES.md` وسجّل الترخيص الأصلي.

## المصادر والتراخيص
التراخيص الأصلية محفوظة في `licenses/<source-id>/LICENSE`، والسجل الكامل للمصادر والمسارات والنسخ والتراخيص موجود في `registry.json` و`SOURCES.md`. لا تستخدم Agent من مصدر خارجي قبل مراجعة شروط ترخيصه.