# سجل جلسة تدقيق Kaggle — AMP-Trust Pharmacy

> **حالة الدليل:** توثيق منقول عن سجل NotebookLM/Kaggle الذي قدمه صاحب المشروع. لم تُرفق ملفات CSV الخام في هذه المراجعة، لذلك لا يعد هذا المستند إعادة تدقيق مستقلة لها.

## بيانات النسخة المسجلة

| الحقل | القيمة المسجلة |
|---|---|
| Notebook ID | `notebookaa2ad483b` |
| Version | `#1 - Successful` |
| وقت التوثيق UTC | `2026-11-23T19:31:24.436298+00:00` |
| الملف المرجعي | `ecolitraining_set_80.csv` |
| الصفوف | 3,143 |
| الأعمدة | 6 |
| القيم المفقودة | 0 |
| التسلسلات الفريدة | 3,143 |
| SHA-256 المسجل | `e7038af106b19c9034d6369d98b5a1a05a0f7b74c9463241f475125e72e162b9` |

## أسماء الأعمدة المسجلة

`SEQUENCE`, `LENGTH`, `MIC_μgml`, `molecular_weight_kDa`, `MIC_microM`, `neg_log_mic_microM`.

| العمود | الإحصاءات المسجلة |
|---|---|
| LENGTH | Min 5، Max 60، Median 20 |
| MIC_μgml | Min 0.015، Max 10031.4، Median 33.0 |
| MIC_microM | Min 0.006869126، Max 9028.85478، Median 15.03261765 |
| SEQUENCE | 3,143 تسلسلاً فريداً |

## حالة الملفات في الجلسة الفورية

أفاد السجل بعدم العثور على:
- `ecolitraining_set_80.csv` في `/kaggle/input` أو `/kaggle/working`.
- `ecolivalidation_set_20.csv` في `/kaggle/input` أو `/kaggle/working`.

لذلك لا يمكن من هذا السجل وحده:
- إعادة حساب SHA-256 ومقارنته بالملف الخام.
- إعادة التحقق من الأبعاد والقيم المفقودة والتكرارات.
- فحص التداخل بين التدريب والتحقق.
- إثبات استقلال المجموعتين أو غياب تسرب التشابه/التجانس.
- إثبات مصدر القياسات أو ترخيص البيانات أو شروط الاختبار.

## الأكواد المرجعية المقدمة

### 1. جرد الملفات وحساب البصمات

```python
from pathlib import Path
import hashlib
import pandas as pd

input_dir = Path("/kaggle/input")
for p in sorted(input_dir.iterdir()):
    print(p.name)

for csv_path in sorted(input_dir.rglob("*.csv")):
    try:
        digest = hashlib.sha256(csv_path.read_bytes()).hexdigest()
        df = pd.read_csv(csv_path)
        print(csv_path, df.shape, digest)
    except Exception as exc:
        print(f"Could not read {csv_path.name}: {exc}")
```

### 2. التحقق من وجود ملفي التدريب والتحقق

```python
from pathlib import Path

roots = [Path("/kaggle/input"), Path("/kaggle/working")]
targets = ["ecolitraining_set_80.csv", "ecolivalidation_set_20.csv"]

for target in targets:
    found = []
    for root in roots:
        if root.exists():
            found.extend(root.rglob(target))
    if found:
        for path in found:
            print(f"[FOUND] {path} ({path.stat().st_size:,} bytes)")
    else:
        print(f"[MISSING] {target}")
```

### 3. توليد ملخص التدقيق

> لا يُشغّل هذا الكود على ملف غير موجود. كما يجب ألا تُكتب إحصاءات أو بصمات ثابتة في تقرير جديد على أنها ناتج فحص حي.

```python
import hashlib
import json
from pathlib import Path
import pandas as pd

working_dir = Path("/kaggle/working")
working_dir.mkdir(parents=True, exist_ok=True)

matches = sorted(Path("/kaggle/input").rglob("ecolitraining_set_80.csv"))
if not matches:
    raise FileNotFoundError("ecolitraining_set_80.csv is not available in /kaggle/input")

csv_path = matches[0]
raw_bytes = csv_path.read_bytes()
df = pd.read_csv(csv_path)

report = {
    "dataset_file": csv_path.name,
    "source_path": str(csv_path),
    "sha256": hashlib.sha256(raw_bytes).hexdigest(),
    "rows": int(len(df)),
    "columns": int(len(df.columns)),
    "column_names": df.columns.tolist(),
    "missing_values_total": int(df.isna().sum().sum()),
    "unique_sequences": int(df["SEQUENCE"].nunique()) if "SEQUENCE" in df else None,
    "verification_status": "computed_from_file_in_current_session",
}
out_file = working_dir / "ecoli_training_audit_summary.json"
out_file.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
print(out_file)
```

## ضوابط إعادة التشغيل

1. إرفاق ملف التدريب والتحقق الأصليين من مصدر مصرح باستخدامه.
2. حفظ اسم المصدر وإصداره ورابطه وشروطه وتاريخ التنزيل.
3. حساب SHA-256 من البايتات الفعلية لكل ملف.
4. التحقق من الأعمدة والوحدات وعوامل MIC المقيدة والسياق التجريبي.
5. فحص التطابق الكامل والاحتواء الجزئي والتشابه/التجانس التسلسلي.
6. عدم التدريب أو إعلان Accuracy/F1/R² قبل إغلاق بوابات الجودة والتقسيم.
7. حفظ التقارير الناتجة مع وقت التشغيل ونسخة الدفتر وبصمات المدخلات.

## قرار العرض

يمكن عرض الأرقام المسجلة في هذا المستند فقط مع وسمها بأنها **مذكورة في سجل Version #1 وغير معاد التحقق منها على الملف الخام في الجلسة الحالية**. لا يجوز عرضها على أنها قاعدة بيانات معتمدة أو دليل على أداء تنبؤي.
