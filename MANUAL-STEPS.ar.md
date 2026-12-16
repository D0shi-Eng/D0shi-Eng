# خطوات يدوية على واجهة GitHub

بعض إعدادات GitHub لا تُعدَّل من ملفات المستودع، بل من صفحة المستودع نفسها (زر ⚙ بجوار **About**). هذا الملف يجمع النصوص الجاهزة للنسخ.

## مستودع Octopus (أخطبوط)

الرابط: https://github.com/D0shi-Eng/Octopus

### الوصف (Description)

الوصف الحالي على GitHub صحيح ويمكن إبقاؤه:

```text
أخطبوط — Evidence-based audit desk for AI-written code: multi-engine detection, four verification gates, sandboxed checks, SARIF & SBOM
```

بديل مقترح أدق تقنياً (≤ 350 حرفاً):

```text
أخطبوط — Evidence-based audit desk for AI-written code: multi-engine static & data-flow analysis, four verification gates, Docker execution proofs, SARIF 2.1.0 & CycloneDX SBOM | منظومة تدقيق تراجع الشيفرة المولّدة بالذكاء الاصطناعي بالأدلة
```

### الموضوعات (Topics)

الموضوعات الحالية (12): `ai-agents` `arabic` `code-review` `devsecops` `electron` `llm` `sarif` `sast` `sbom` `security` `static-analysis` `taint-analysis`

موضوعات مقترح إضافتها (GitHub يسمح بـ 20 كحد أقصى، فيصبح المجموع 20):

```text
application-security
ai-generated-code
vulnerability-detection
false-positive-reduction
supply-chain-security
cyclonedx
tree-sitter
semgrep
```

كل موضوع مقترح يقابله شيء موجود في الشيفرة: SBOM بصيغة CycloneDX 1.5 (`src/core/report/sbom.ts`)، وقواعد semgrep المحلية (`catalog/semgrep/offline.yml`)، وأشجار Tree-sitter (`src/core/analysis/syntax`)، وبوابات التحقق (`src/core/verify`).

### ملاحظات للمالك (لا تعدّل شيفرة Octopus)

- شارة الإصدار في `README.en.md` تعرض `0.3.1` بينما آخر إصدار منشور هو **v0.7.0**.
- قسم *Development and testing* يذكر 294 اختباراً؛ التشغيل الفعلي على v0.7.0 أعطى **345 ناجحاً و1 متخطى** (46 ملفاً).
- عبارة «Tree-sitter syntax trees for 11 languages» تقابلها في `parser.ts` عشر قواعد: javascript, typescript, tsx, python, go, java, c-sharp, php, ruby, rust.

## مستودع الواجهة (D0shi-Eng)

- تأكد من تثبيت Octopus ضمن **Pinned repositories** في صفحة الحساب (تم حسب إفادتك).
- إحصاءات الواجهة تُحدَّث تلقائياً كل اثنين، أو يدوياً من تبويب **Actions ← Refresh profile stats ← Run workflow**.
