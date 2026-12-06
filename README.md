# الثقة في الببتيدات | AMP-Trust Pharmacy

**الاسم العربي:** الثقة في الببتيدات.

**Computational Framework for Antimicrobial Peptide Screening, Safety Assessment, and Evidence-Based Evaluation**

إطار حاسوبي لفحص الببتيدات المضادة للميكروبات وتقييم سلامتها وتحليل الأدلة العلمية.

> **التطبيق المباشر:** [افتح AMP-Trust Pharmacy على Streamlit](https://amp-trust-pharmacy-abdo.streamlit.app/)
>
> **المصدر البرمجي:** [GitHub — AMP-Trust-Pharmacy](https://github.com/alqayadhia123/AMP-Trust-Pharmacy) · الفرع الافتراضي: `main`
>
> **ملاحظة النشر:** رابط التطبيق هو نقطة الوصول إلى النموذج المستضاف. لا يُعد وجود الرابط دليلاً على أن نسخة Streamlit الحية قد سحبت تلقائياً آخر Commit بعد الدمج؛ تحقق من سجل التطبيق في Streamlit Community Cloud قبل العرض أو التقييم.


## Project scope
AMP-Trust Pharmacy is a computational research project for data curation, peptide sequence quality control, physicochemical feature extraction, baseline machine-learning evaluation, uncertainty-aware prioritization, and evidence traceability.

**It does not discover or validate a drug, establish clinical efficacy, or prove safety.** Predictions are computational hypotheses requiring experimental validation. Missing activity data must not be interpreted as inactivity; missing toxicity data must not be interpreted as safety.

## Data sources
- [APD6](https://aps.unmc.edu/) — antimicrobial peptide records and annotations.
- [DBAASP](https://dbaasp.org/) — peptide activity and safety-related experimental measurements.
- [CAMP](http://www.camp.bicnirrh.res.in/) — complementary AMP sequence/classification resource.
- [UniProt](https://www.uniprot.org/) — supporting protein reference data, not a substitute for experimental MIC measurements.

Check each source's current access terms, license, version, and citation requirements before downloading or redistributing data. Raw database exports are not included in this repository.

## Repository status
The repository contains the research scaffold, data-audit notebooks, preprocessing modules, tests, and an initial Streamlit sequence-descriptor prototype. No validated activity-prediction model, experimental result, or candidate ranking is currently published.

## Environment
Designed for **Kaggle Notebooks** using Python. Start with CPU-only execution; a GPU is not required for the initial audit and baseline workflow.

1. Create a Kaggle Notebook.
2. Add permitted database exports using **Add Input**.
3. Set input paths in your notebook/configuration; Kaggle inputs are read-only under `/kaggle/input/`.
4. Write generated reports to `/kaggle/working/`.
5. Save a notebook version or download outputs to retain them.

Install the initial dependencies:
```bash
pip install -r requirements-p0.txt
```

## Planned workflow
1. Inventory and provenance audit.
2. Sequence and measurement quality checks.
3. Physicochemical feature extraction.
4. Similarity-aware grouping and leakage-resistant data splitting.
5. Baseline models (only after data quality gates pass).
6. Optional ESM-2 embeddings and model comparison.
7. Calibration, uncertainty analysis, interpretability, and evidence-based prioritization.

All model comparisons must use the same pre-defined train/validation/test split. Sequence similarity must be considered before final splitting to reduce homology leakage.

## Scientific safeguards
- Preserve raw measurements and qualifiers (e.g. `<`, `>`) with units, organism/strain, assay conditions, and source identifiers.
- Do not silently convert censored MIC values into exact point values.
- Calculate selectivity index (HC50/MIC) only when measurements are compatible and units/conditions are interpretable.
- Keep predicted activity, observed activity, observed toxicity, missing safety evidence, and uncertainty as distinct fields.
- Do not treat database absence as a negative label.
- Do not publish fabricated data, performance metrics, or citations.

## Repository structure

- `app.py`, `requirements.txt`: Streamlit prototype for sequence analysis, optional constrained explanation, and user-supplied evidence-table auditing (descriptors only; no activity prediction).
- `notebooks/`: Kaggle inventory and data-audit notebooks currently tracked in Git.
- `notebooks/03_ecoli_train_validation_audit.ipynb`: exact-overlap and substring audit for the E. coli training/validation files; homology independence remains unverified.
- `docs/ECOLI_TRAIN_VALIDATION_AUDIT_AR.md`: Arabic run guide and interpretation limits for the split audit.
- `src/preprocessing/ecoli_training_audit.py`: structural, sequence, molecular-weight, and MIC unit-consistency audit for the user-supplied E. coli comparison CSV.
- `docs/ECOLI_TRAINING_SET_80_AR.md`: source registration, initial file checks, and comparison safeguards for the E. coli dataset.
- `src/preprocessing/`: sequence, tabular-data, provenance, and MIC preprocessing utilities.
- `config/`: data-source, preprocessing, model, and evaluation configuration.
- `tests/`: automated tests for preprocessing and notebook structure.
- `docs/`: methodology and data dictionary. The E. coli comparison file is registered as user-supplied with provenance/license pending; see its documentation before use.
- `reports/FILE_MANIFEST.md`: reported Kaggle artifact inventory and verification status.

Kaggle working-directory outputs and trained weights are not assumed to be present in this repository. See the manifest for their current disposition.


## SHIRAA 2026 presentation and evidence documents
- [First presentation draft (7 slides)](docs/SHIRAA_FIRST_PRESENTATION_DRAFT_AR.md)
- [Revised SHIRAA presentation V1 (7 slides; evidence-bounded)](docs/SHIRAA_PRESENTATION_V1_AR.md)
- [Kaggle audit session record and limitations](docs/KAGGLE_SESSION_AUDIT_RECORD_AR.md)
- [AMP-Trust Academy training models catalog](docs/TRAINING_MODELS_CATALOG_AR.md)
- [Solution blueprint](docs/SOLUTION_BLUEPRINT_AR.md)

## Tests
```bash
pytest -q
```

Functional UI smoke test: `tests/test_streamlit_app.py`. The synthetic, non-experimental upload fixture is `examples/amp_trust_smoke_test.csv` and is explicitly labeled as non-experimental.

## License and data
No license is assigned to third-party database contents. Review source terms before use. A project code license can be selected separately before public release.



## AI use and reproducible local setup

### What is computed without generative AI
The application validates and normalizes the peptide input, then calculates five physicochemical descriptors with **Biopython / ProtParam**: molecular weight, theoretical pI, aromaticity, instability index, and GRAVY. These are computational descriptors, not experimental antimicrobial activity, toxicity, or safety results.

### Optional Cent AI explanation
Cent AI is called only after the user explicitly enables it and clicks **"اطلب تفسيراً وصفياً"**. The integration in `cent_ai.py` sends:
- sequence length (number of residues);
- the five calculated descriptor values.

**The raw peptide sequence is not included in the Cent AI request payload.** Cent AI provides explanatory text only; it does not calculate or modify the descriptor values and is not an experimental evidence source. The returned text is passed through the project's limited rule-based checks and still requires human scientific review. Those checks are not comprehensive semantic fact-checking.

### Run the Streamlit prototype locally

Requirements: Python 3.10+ (use a compatible environment), Git, and internet access to install dependencies.

```bash
git clone https://github.com/alqayadhia123/AMP-Trust-Pharmacy.git
cd AMP-Trust-Pharmacy
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

The application can run its deterministic sequence-analysis workflow without Cent AI credentials. To enable optional explanation, configure `CENT_AI_API_KEY` and `CENT_AI_MODEL` through environment variables or Streamlit Secrets. Never place credentials in source files, notebooks, screenshots, commits, or issue comments.

Example environment-variable setup (use your own secret value locally; do not paste it into GitHub):

```bash
export CENT_AI_API_KEY="YOUR_KEY"
export CENT_AI_MODEL="YOUR_MODEL_ID"
```

For Streamlit Community Cloud, add the same names in the app's Secrets settings. The model identifier must be one supported by the Cent AI account. Requests are made to the Cent AI OpenAI-compatible API endpoint configured in `cent_ai.py`.

### Evidence-table audit
The separate evidence-table panel accepts user-supplied UTF-8 CSV/TSV files up to 10 MiB. It checks required context fields, sequence format, MIC parsing while preserving qualifiers such as `<` and `>`, duplicate sequences, and a SHA-256 fingerprint, and can export a JSON audit report. It does **not** authenticate source records, review licenses, harmonize units, validate scientific claims, or connect directly to APD6, DBAASP, or CAMP. Use only files you are authorized to process.

### Tests

```bash
pytest -q
```

A passing test suite demonstrates only that the covered software tests passed for the tested commit; it does not establish biological validity or model performance.

## Secrets, privacy, and contribution transparency

- Do not commit API keys, passwords, access tokens, private user data, or restricted database exports.
- Configure credentials only through environment variables or the hosting platform's secret manager.
- The evidence-audit function processes the uploaded bytes in memory and does not write the upload to disk or a database through that function. This statement does not replace review of hosting-provider logs, session handling, or platform retention policies.
- Declare third-party libraries, models, datasets, and reused code, and follow their licenses and citation requirements.
- The repository has a pre-hackathon prototype baseline. See [the SHIRAA participation integrity and timeline disclosure](docs/SHIRAA_INTEGRITY_AND_TIMELINE_AR.md) and distinguish earlier work from changes made during the hackathon.
- The repository's security-audit workflow is available under `.github/workflows/security-audit.yml`. Do not claim the repository is secret-free solely because the workflow exists; cite a successful scan of the exact submission commit.


## Web app (initial prototype)

A Streamlit interface is provided in `app.py`. The current version performs:
- Input normalization and validation for standard amino-acid sequences.
- Basic physicochemical descriptor calculation with Biopython ProtParam.
- Explicit display of the prototype's scientific limitations.

**Activity prediction is intentionally disabled.** This repository does not currently contain a validated, versioned model artifact or a documented training-time preprocessing pipeline. Do not interpret sequence descriptors as antimicrobial activity, toxicity, or safety predictions.

### Run locally or deploy

Install the app dependencies:

```bash
pip install -r requirements.txt
streamlit run app.py
```

For Streamlit Community Cloud, connect this repository, select branch `main`, and set the main file path to `app.py`. The app uses only the dependencies in `requirements.txt`; the Kaggle research environment remains separately defined in `requirements-p0.txt`.

Before enabling any model inference, document the target-label definition, training dataset provenance, exact preprocessing/encoding, model version and checksum, homology-aware held-out evaluation, calibration, and limitations. Never expose an uncalibrated model score as clinical confidence.


## Data availability and artifact policy

Raw exports and derived datasets originating from CAMP, DBAASP, APD6, or other third-party resources are not redistributed here by default. Users must obtain source data under the applicable terms and verify whether derived data may be shared. The artifact manifest records reported local outputs but does not claim that their hashes, contents, licenses, or scientific validity have been independently verified.

## Hackathon workshop deliverables (Arabic)

- [Workshop 01 — Project Definition Canvas](docs/PROJECT_DEFINITION_CANVAS_AR.md)
- [Workshop 02 — Solution Blueprint](docs/SOLUTION_BLUEPRINT_AR.md)
- [Workshop 03 — Working Prototype and Test Scenarios](docs/WORKING_PROTOTYPE_AR.md)
- [Hackathon Readiness and Evidence Checklist](docs/HACKATHON_READINESS_AR.md)

## مخرجات هاكاثون شراع 2026 — بالعربية

- [الورشة 01 — هندسة المشكلة والقيمة والأدلة (النسخة التنفيذية الموسعة)](docs/WORKSHOP_01_PROBLEM_VALUE_EVIDENCE_AR.md)

- [الورشة 01 — تعريف المشكلة والقيمة](docs/PROJECT_DEFINITION_CANVAS_AR.md)
- [الورشة 02 — المخطط الهندسي للحل](docs/SOLUTION_BLUEPRINT_AR.md)
- [الورشة 03 — النموذج الأولي وسيناريوهات الاختبار](docs/WORKING_PROTOTYPE_AR.md)
- [الورشة 04 — تقرير التقييم وخارطة التنفيذ](docs/VALIDATION_REPORT_AR.md)
- [نموذج وصف المشروع للتسليم](docs/PROJECT_DESCRIPTION_AR.md)
- [مخطط العرض التقديمي الأول (7 شرائح)](docs/PRESENTATION_OUTLINE_AR.md)
- [نص الفيديو التوضيحي (2–3 دقائق)](docs/VIDEO_SCRIPT_AR.md)
- [قائمة التحقق قبل التسليم النهائي](docs/FINAL_SUBMISSION_CHECKLIST_AR.md)
- [حزمة مصادر NotebookLM وأوامر إعداد المواد](docs/NOTEBOOKLM_SOURCE_GUIDE_AR.md)
- [وثيقة جاهزية المشروع والأدلة](docs/HACKATHON_READINESS_AR.md)

- [تدقيق ما قبل الإتاحة العامة: الأسرار والبيانات والتراخيص](docs/PUBLIC_RELEASE_AUDIT_AR.md)

## Kaggle preparation status

تم تجهيز جزء من مسار المشروع للعمل على Kaggle Notebooks:
- `notebooks/00_kaggle_inventory.ipynb`: فحص البيئة وجرد ملفات `/kaggle/input` و`/kaggle/working` مع حساب SHA-256.
- `notebooks/01_data_audit.ipynb`: تدقيق أولي لملفات FASTA وCSV/TSV والتسلسلات والتكرارات وقياسات MIC.
- `reports/FILE_MANIFEST.md`: سجل بالملفات المبلغ عنها وحالة التحقق منها.

**تنبيه الدليل:** تم تجهيز الشيفرة والدفاتر، لكن لا يوجد حتى الآن دليل محفوظ على تشغيل الدفاتر في جلسة Kaggle الفعلية أو إنتاج جرد/نتائج تدقيق من بيانات APD6 أو DBAASP أو CAMP. لا تُعرض هذه المرحلة على أنها تحليل بيانات مكتمل أو تدريب نموذج.

## Security and dependency audit

- [تقرير تدقيق ما قبل الإتاحة العامة](docs/PUBLIC_RELEASE_AUDIT_AR.md)
- سير عمل [فحص تاريخ Git للأسرار وتوليد SBOM وجرد تراخيص الاعتماديات](.github/workflows/security-audit.yml). تُرفع المخرجات كـ GitHub Actions artifacts ولا تُضاف تلقائياً إلى المستودع.


## Project demo recording

- [توثيق تسجيل العرض المرئي وحدود الدليل](docs/DEMO_VIDEO_AR.md)

The owner-provided screen recording has been reviewed and documented. The MP4 binary itself is **not yet stored in this repository**; see the documentation for the exact status and the required upload path.


## Application endpoints and repository roles

- [Macy — التطبيق العملي الشامل والملخص](https://macy-abdo.streamlit.app/) — يصفه مالك المشروع بأنه واجهة التطبيق العملي الشامل والملخص.
- [AMP-Trust Pharmacy Streamlit app](https://amp-trust-pharmacy-abdo.streamlit.app/) — التطبيق المرتبط سابقاً بمستودع AMP-Trust.
- [GitHub repository](https://github.com/alqayadhia123/AMP-Trust-Pharmacy) — مصدر الشيفرة والوثائق وسجل التطوير.

**Deployment caveat:** إدراج الرابطين يوضح دورهما وفق إفادة المالك؛ ولا يثبت أن أي تطبيق حي يعرض أحدث Commit أو جميع ميزات فرع التطوير. تحقق من النسخة الحية وتاريخها قبل العرض. لا تُنسب ميزة Evidence Passport إلى التطبيق المنشور قبل دمجها ونشرها بموافقة المالك.

## Project presentation

- [Arabic presentation overview and eight-slide outline](docs/AMP-TRUST_PRESENTATION_AR.md)
- [Google Slides presentation](https://docs.google.com/presentation/d/1morbeeUdccHCHP_Hglh2rugI3OyEVNnT/edit?usp=sharing)
- [Live prototype](https://amp-trust-pharmacy-abdo.streamlit.app/)
- [GitHub repository](https://github.com/alqayadhia123/AMP-Trust-Pharmacy)

The presentation overview is evidence-bounded and distinguishes implemented prototype features from planned work. The original owner-provided logo and editable PPTX binary are not yet stored in this repository; see the presentation document for the current limitation.


## Benchmark sequence validation

- [دليل تدقيق ملف الأدلة التجريبية CSV/TSV](docs/EVIDENCE_AUDIT_GUIDE_AR.md)
- [ملاحظات مجموعة الاختبار المرجعية لتسلسلات الببتيدات](docs/BENCHMARK_DATASET_NOTES_AR.md)
- `tests/test_sequences.py` يغطي تسلسلات الاختبار القياسية السبع، وتطبيع الأحرف الصغيرة، والأحماض الأمينية الملتبسة، والرموز غير الصالحة، وسلوك التسلسل القصير في مدقق الأبجدية الحالي.
- القيم العددية المرسلة مع مجموعة الاختبار لا تُستخدم كقيم مرجعية مؤكدة قبل إعادة حسابها وتوثيق إصدار Biopython ومراجعة مصدر كل تسلسل.
- هذه fixtures لا تمثل نتائج تجريبية للنشاط المضاد للميكروبات أو السمية أو السلامة.

Run the focused tests with:

```bash
pytest -q tests/test_sequences.py tests/test_sequence_input.py
```


## SHIRAA 2026 participation integrity

- [إفصاح العمل السابق والجدول الزمني وشروط المشاركة](docs/SHIRAA_INTEGRITY_AND_TIMELINE_AR.md). The repository contains a pre-hackathon prototype; disclose the baseline and confirm with the organizers that extending it is eligible.

## Evidence-table audit (new prototype capability)

The Streamlit evidence tab accepts a user-supplied UTF-8 CSV/TSV file (maximum 10 MiB) and checks required context fields, sequence format, MIC parsing (preserving qualifiers such as `<` and `>`), duplicate sequences, and a SHA-256 fingerprint. It does not connect to APD6/DBAASP/CAMP, authenticate source records, review licenses, harmonize units, or validate biological claims. Uploaded bytes are processed in memory by this audit function; review hosting/session policies before uploading restricted data. Use the [blank upload template](examples/evidence_upload_template.csv) and see [the Arabic guide](docs/EVIDENCE_AUDIT_GUIDE_AR.md).

## Recorded test scenarios

- [Scenario 1 — Standard reference peptide output](docs/test_scenarios.md): records the owner-reported AMP-Trust application output for `GIGKFLHSAKKFGKAFVGEIMNS`, including its evidence status and reproducibility requirements.


## Reproducible Kaggle audit (added)

- [Kaggle reproducible data-audit notebook](notebooks/02_kaggle_reproducible_audit.ipynb)
- [Arabic execution guide and scientific gates](docs/KAGGLE_REPRODUCIBLE_AUDIT_AR.md)
- Automated notebook validation: `tests/test_kaggle_reproducible_audit.py`.

The notebook inventories user-attached Kaggle inputs, computes full SHA-256 hashes, inspects tabular schemas, audits FASTA symbols and parses MIC qualifiers conservatively. It deliberately blocks model training until provenance, label semantics and similarity-aware splitting have been reviewed. The separately supplied E. coli CSV passes internal schema/sequence/MIC/MW consistency checks but has not been biologically matched to APD6/DBAASP/CAMP; see `docs/ECOLI_TRAINING_SET_80_AR.md`. No APD6/DBAASP/CAMP run is claimed until actual Kaggle outputs are returned.


## SHIRAA 2026 submission and governance pack

The current working submission pack is maintained on branch `feature/amp-trust-academy-unit-01` and remains unmerged:

- [Comprehensive submission dossier](docs/SHIRAA_SUBMISSION_DOSSIER_AR.md)
- [Security, privacy and threat model](docs/SECURITY_PRIVACY_THREAT_MODEL_AR.md)
- [Data sources and dataset register](docs/DATA_SOURCES_AND_DATASET_REGISTER_AR.md)
- [Kaggle and NotebookLM execution guide](docs/KAGGLE_NOTEBOOKLM_EXECUTION_GUIDE_AR.md)
- [Release gates and closure checklist](docs/RELEASE_GATES_AND_CLOSURE_AR.md)
- [Demo script and judge Q&A](docs/DEMO_AND_JUDGE_QA_AR.md)
- [AMP-Trust Academy Unit 01](pages/1_AMP_Trust_Academy.py)
- [Unit 01 instructional design](docs/AMP_TRUST_ACADEMY_UNIT_01_AR.md)
- [Dataset provenance registry](data/metadata/dataset_registry.csv)

**Release warning:** the repository is private; do not submit its URL to judges until access is intentionally granted. The pre-hackathon prototype baseline and eligibility question are disclosed in the dossier. No merge, repository-publicity change, or deployment is implied by this documentation.
