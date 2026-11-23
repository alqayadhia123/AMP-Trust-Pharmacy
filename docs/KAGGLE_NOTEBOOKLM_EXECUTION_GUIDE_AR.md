# دليل Kaggle وNotebookLM — AMP-Trust

**الغرض:** تنظيم الدفاتر ومصادر المعرفة والمواد المساندة للتقديم دون خلط التحضير البرمجي بنتائج تنفيذ فعلية.

## 1. خريطة الدفاتر الموجودة

| Notebook | الدور | مخرجات متوقعة | حالة الدليل |
|---|---|---|---|
| notebooks/00_kaggle_inventory.ipynb | جرد البيئة والملفات وخصائصها | inventory CSV/JSON | الدفتر موجود؛ لا توجد مخرجات تنفيذ محفوظة تثبت تشغيله في نسخة Git |
| notebooks/01_data_audit.ipynb | تدقيق FASTA والجداول والتسلسلات والقيم | audit summaries | الدفتر موجود؛ أعد التشغيل على المدخلات الفعلية |
| notebooks/02_kaggle_reproducible_audit.ipynb | جرد provenance/schema/MIC وملفات المصدر | JSON/CSV في /kaggle/working/amp_trust_audit | الدفتر موجود؛ لا يعتبر تشغيله مثبتاً دون outputs |
| notebooks/03_ecoli_train_validation_audit.ipynb | exact overlap وsubstring بين train/validation | overlap JSON + pairs CSV | لا يعمل حتى إضافة الملفين الحقيقيين إلى Add Input |

## 2. خطوات Kaggle التشغيلية

1. افتح دفتر Kaggle المرتبط بالمشروع.
2. اختر Add Input.
3. أضف الملفات الفعلية المصرح باستخدامها؛ لا تكتف بإضافة Notebook الباحث كمصدر.
4. تحقق في خلية inventory من ظهور الملفات تحت /kaggle/input.
5. لا تغير ملفات الإدخال؛ فهي read-only.
6. شغّل خلايا الدفتر بالترتيب أو Run All.
7. تحقق من عدم وجود Traceback ومن وجود المخرجات الفعلية في /kaggle/working/amp_trust_audit/.
8. راجع JSON/CSV الناتج، وعدد السجلات، وSHA-256 الكامل.
9. احفظ نسخة Notebook ذات Version واضح، ونزّل outputs.
10. لا تنقل البيانات الخام إلى GitHub قبل إغلاق بوابة الترخيص.

### الملفات اللازمة لتدقيق E. coli
- ecolitraining_set_80.csv
- ecolivalidation_set_20.csv

وجود __notebook__.ipynb أو best_model.weights.h5 في مجلد notebook لا يعني أن CSVs أضيفت إلى مدخلات الدفتر. لا تعتمد uniq_ecoli_498seq.csv كبديل عن validation.

## 3. قاعدة التدريب الآمن

لا يبدأ تدريب ML/DL قبل:
- إثبات المصدر والترخيص والحق في الاستخدام.
- توثيق تعريف label والقياس.
- توحيد الكائن/السلالة/الطريقة/الوحدات أو فصلها.
- تدقيق duplicates وexact overlap.
- homology-aware clustering/splitting (مثل MMseqs2 أو CD-HIT بإعدادات موثقة) قبل final split.
- تحديد train/validation/test دون تسرب.
- حفظ preprocessing والseed والإصدارات وhashes.
- إنشاء baseline بسيط ومقارنته على نفس التقسيم.
- توثيق uncertainty/calibration وحدود التعميم.

لا تستخدم Accuracy/F1/R² أو اسم «نموذج متحقق» قبل هذا المسار. لا تعالج MIC المقيدة (< أو >) كقيم دقيقة دون طريقة إحصائية مناسبة.

## 4. تجهيز NotebookLM

### المصادر التي تضاف كمستندات
أضف هذه الملفات كروابط مستقلة أو ملفات Markdown/PDF:
1. README.md
2. docs/SHIRAA_SUBMISSION_DOSSIER_AR.md
3. docs/SECURITY_PRIVACY_THREAT_MODEL_AR.md
4. docs/DATA_SOURCES_AND_DATASET_REGISTER_AR.md
5. docs/FINAL_SUBMISSION_CHECKLIST_AR.md
6. docs/SHIRAA_INTEGRITY_AND_TIMELINE_AR.md
7. docs/PROJECT_DEFINITION_CANVAS_AR.md
8. docs/SOLUTION_BLUEPRINT_AR.md
9. docs/WORKING_PROTOTYPE_AR.md
10. docs/VALIDATION_REPORT_AR.md
11. docs/PRESENTATION_OUTLINE_AR.md
12. docs/VIDEO_SCRIPT_AR.md
13. docs/DEMO_VIDEO_AR.md
14. reports/FILE_MANIFEST.md
15. docs/AMP_TRUST_ACADEMY_UNIT_01_AR.md

روابط الفرع:
https://github.com/alqayadhia123/AMP-Trust-Pharmacy/tree/feature/amp-trust-academy-unit-01

إذا لم يقبل NotebookLM رابط GitHub، استخدم Raw أو نزّل الملف بصيغة Markdown وارفعه كمصدر. لا ترفع CSVs محمية أو أسرار أو مفاتيح API.

### تعليمات NotebookLM المقترحة
استخدم هذا prompt بعد إضافة المصادر:

> أنشئ ملخصاً تنفيذياً عربياً لمشروع AMP-Trust اعتماداً حصراً على المصادر المرفقة. صنّف كل عبارة إلى: (1) تنفيذ موثق، (2) معلومة أبلغ عنها صاحب المشروع ولم تتحقق مستقلاً، (3) خطة مستقبلية، (4) ادعاء محظور/غير مدعوم. لا تخترع نتائج أو أرقاماً أو تراخيص أو أسماء أعضاء. أبرز تاريخ خط الأساس السابق للهاكاثون، وحدود Cent AI، وعدم وجود نموذج نشاط/سمية معتمد أو قاعدة بيانات داخلية. أرفق اسم الملف الذي يدعم كل حقيقة.

### prompt إعداد العرض
> اقترح عرضاً عربياً من 7 شرائح للجنة شراع: المشكلة، المستخدم، الحل، عرض حي، الذكاء الاصطناعي والحوكمة، نموذج الاستدامة، خطة التحقق. لا تعرض سوى وظائف منفذة. ضع ملاحظة واضحة عن خط الأساس السابق للهاكاثون ومساهمات فترة التحدي. لا تخترع نتائج MIC أو أداء ML أو شهادات أو مستخدمين.

### prompt الفيديو
> أنشئ storyboard لفيديو 2–3 دقائق، مع توقيت ومشهد ونص تعليق ولقطة فعلية مطلوبة. لا تولد لقطة واجهة أو تقريراً على أنه حقيقي. ضع placeholders لأي لقطة لم تُسجل بعد.

## 5. قائمة مخرجات NotebookLM/Kaggle المطلوبة
- [ ] Notebook 00 run output محفوظ.
- [ ] Notebook 02 run output محفوظ.
- [ ] ملفات البيانات الصحيحة ظاهرة في Kaggle Inputs.
- [ ] Notebook 03 run output محفوظ بعد توفر train + validation.
- [ ] تقرير overlap وhashes كاملة محفوظة.
- [ ] نسخة notebook نهائية محفوظة.
- [ ] مصادر NotebookLM مضافة ومراجعة.
- [ ] الشرائح والفيديو تم تدقيقهما بشرياً مقابل الكود.
