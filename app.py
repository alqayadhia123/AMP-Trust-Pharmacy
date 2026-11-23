"""AMP-Trust Pharmacy — evidence-aware peptide descriptor prototype."""
from __future__ import annotations

import csv
import io
import math
import time
from datetime import datetime, timezone

import streamlit as st

from src.preprocessing.descriptors import calculate_descriptors
from src.preprocessing.sequences import normalize_sequence_input

STANDARD_AA = set("ACDEFGHIKLMNPQRSTVWY")
MAX_LENGTH = 500
DESCRIPTOR_HELP = {
    "Molecular weight (Da)": ("الوزن الجزيئي", "Da", "الكتلة الجزيئية المحسوبة من تسلسل الأحماض الأمينية."),
    "Theoretical pI": ("النقطة الأيزوكهربائية النظرية", "pH", "قيمة نظرية يكون عندها صافي الشحنة المحسوبة قريباً من الصفر."),
    "Aromaticity": ("الأروماتية", "نسبة", "نسبة الأحماض الأمينية العطرية وفق تعريف ProtParam."),
    "Instability index": ("مؤشر عدم الاستقرار", "قيمة حسابية", "مؤشر تسلسلي؛ لا يثبت الثبات داخل الجسم أو السلامة."),
    "GRAVY": ("متوسط المحبة/الكراهية للماء", "قيمة حسابية", "متوسط معامل hydropathy لبقايا التسلسل."),
}


def validate_sequence(sequence: str) -> tuple[bool, str]:
    if not sequence:
        return False, "أدخل تسلسل ببتيد أولاً."
    if len(sequence) < 2:
        return False, "يجب أن يتكون التسلسل من حمضين أمينيين على الأقل."
    if len(sequence) > MAX_LENGTH:
        return False, f"الحد الأقصى المدعوم حالياً هو {MAX_LENGTH} حمضاً أمينياً."
    invalid = sorted(set(sequence) - STANDARD_AA)
    if invalid:
        return False, "رموز غير مدعومة: " + ", ".join(invalid)
    return True, ""


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def _make_csv(descriptors: dict[str, float]) -> bytes:
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["descriptor", "value"])
    for name, value in descriptors.items():
        writer.writerow([name, f"{value:.8g}"])
    return buffer.getvalue().encode("utf-8-sig")


def _make_report(analysis: dict, ai_text: str | None) -> str:
    rows = "\n".join(
        f"| {DESCRIPTOR_HELP[name][0]} ({name}) | {value:.6g} | {DESCRIPTOR_HELP[name][1]} |"
        for name, value in analysis["descriptors"].items()
    )
    ai_section = ai_text if ai_text else "لم يُطلب تفسير Cent AI في هذه الجلسة."
    events = "\n".join(
        f"- {event['stage']}: {event['status']} ({event['duration_ms']:.1f} ms)"
        for event in analysis["events"]
    )
    return f"""# AMP-Trust Pharmacy — تقرير تحليل تسلسل

- وقت التحليل: {analysis['created_at']}
- حالة التحقق: ناجح
- طول التسلسل: {len(analysis['sequence'])} حمضاً أمينياً
- التسلسل: \`{analysis['sequence']}\`

## الواصفات المحسوبة

| الخاصية | القيمة | الوحدة/النوع |
|---|---:|---|
{rows}

## الأدلة التجريبية

لم يتم ربط مصادر APD/DBAASP/CAMP آلياً في هذه النسخة؛ لذلك لا تُعرض قيم MIC أو MBC تجريبية.

## التفسير الذكي

{ai_section}

## التحقق والحوكمة

- تم التحقق من رموز التسلسل وطوله قبل الحساب.
- تم حساب الواصفات بواسطة Biopython/ProtParam.
- لا توجد في هذه النسخة طبقة مستقلة للتحقق الدلالي من كل ادعاء لغوي.
- لا تُفسر الواصفات بوصفها إثباتاً للنشاط المضاد للميكروبات أو السمية أو السلامة.

## الحدود العلمية

هذا التقرير أداة مساعدة بحثية وتعليمية. لا يمثل تشخيصاً أو توصية علاجية أو نتيجة مخبرية أو إثباتاً للفعالية أو السلامة. يلزم التحقق التجريبي والمراجعة البشرية المختصة.

## سجل التنفيذ

{events}
"""


st.set_page_config(
    page_title="AMP-Trust Pharmacy",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
      .block-container {max-width: 1380px; padding-top: 1.6rem; padding-bottom: 3rem;}
      [data-testid="stMetric"] {background: rgba(30, 110, 125, .055); padding: 14px 16px; border-radius: 12px; border: 1px solid rgba(30, 110, 125, .12);}
      div[data-testid="stTabs"] button {font-weight: 600;}
      .amp-subtitle {color: #527080; font-size: .95rem; margin-top: -.4rem;}
      .amp-kicker {color: #16877F; font-size: .78rem; font-weight: 700; letter-spacing: .08em; text-transform: uppercase;}
    </style>
    """,
    unsafe_allow_html=True,
)

if "analysis" not in st.session_state:
    st.session_state["analysis"] = None
if "ai_text" not in st.session_state:
    st.session_state["ai_text"] = None
if "ai_error" not in st.session_state:
    st.session_state["ai_error"] = None

with st.sidebar:
    st.markdown("## 🧬 AMP-Trust")
    st.caption("Research workspace · Prototype")
    st.divider()
    st.markdown("**حالة مساحة العمل**")
    if st.session_state["analysis"]:
        st.success("يوجد تحليل في الجلسة الحالية")
    else:
        st.info("بانتظار إدخال تسلسل")
    detail_level = st.selectbox("مستوى الشرح", ["مبسط", "علمي", "تقني"], index=1)
    enable_ai = st.toggle("إتاحة التفسير عبر Cent AI", value=False)
    st.caption("لا يتم إرسال التسلسل إلى Cent AI إلا عند طلب التفسير صراحةً.")
    st.divider()
    st.markdown("**حدود النسخة الحالية**")
    st.caption("حساب الواصفات والتحقق متاحان. تكامل قواعد الأدلة وRAG غير موصول بعد.")
    st.caption("لا يوجد نموذج نشاط أو سمية معتمد في هذا النموذج الأولي.")
    if st.button("مسح التحليل الحالي", use_container_width=True):
        for key in ("analysis", "ai_text", "ai_error", "sequence_input", "ai_cost"):
            st.session_state.pop(key, None)
        st.rerun()

st.markdown('<div class="amp-kicker">BIOINFORMATICS · PEPTIDE RESEARCH</div>', unsafe_allow_html=True)
st.title("AMP-Trust Pharmacy")
st.markdown('<div class="amp-subtitle">From Peptide Sequences to Evidence-Aware Insights</div>', unsafe_allow_html=True)
st.write(
    "منصة بحثية مساعدة لتحليل تسلسلات الببتيدات وحساب خصائصها الفيزيائية والكيميائية، "
    "مع الفصل بين الحسابات والأدلة التجريبية والتفسير الآلي."
)

with st.container(border=True):
    st.subheader("تحليل تسلسل جديد")
    st.write("أدخل تسلسلاً خاماً أو سجل FASTA واحداً. لن تُدمج سجلات FASTA المتعددة.")
    with st.form("peptide_analysis_form"):
        raw_sequence = st.text_area(
            "تسلسل الببتيد / Peptide sequence",
            key="sequence_input",
            height=125,
            placeholder=">peptide_001\nKWKLFKKIGAVLKVL",
            help="الأحماض الأمينية القياسية فقط: A C D E F G H I K L M N P Q R S T V W Y. الحد الأقصى 500 بقايا.",
        )
        submitted = st.form_submit_button("تحقق واحسب الخصائص", type="primary", use_container_width=True)

if submitted:
    events = []
    try:
        start = time.perf_counter()
        candidate = normalize_sequence_input(raw_sequence)
        valid, message = validate_sequence(candidate)
        events.append({
            "stage": "Sequence validation",
            "status": "نجاح" if valid else "فشل",
            "duration_ms": (time.perf_counter() - start) * 1000,
        })
        if not valid:
            st.session_state["analysis"] = None
            st.session_state["ai_text"] = None
            st.session_state["ai_error"] = None
            st.error(message)
        else:
            start = time.perf_counter()
            descriptors = calculate_descriptors(candidate)
            if not all(math.isfinite(value) for value in descriptors.values()):
                raise ValueError("نتجت قيمة غير منتهية من محرك الواصفات.")
            events.append({
                "stage": "Biopython / ProtParam",
                "status": "نجاح",
                "duration_ms": (time.perf_counter() - start) * 1000,
            })
            st.session_state["analysis"] = {
                "sequence": candidate,
                "descriptors": descriptors,
                "created_at": _utc_now(),
                "events": events,
            }
            st.session_state["ai_text"] = None
            st.session_state["ai_error"] = None
    except ValueError as exc:
        st.session_state["analysis"] = None
        st.error(str(exc))
    except Exception as exc:
        st.session_state["analysis"] = None
        st.error(f"تعذر إكمال الحساب. نوع الخطأ: {type(exc).__name__}")

analysis = st.session_state.get("analysis")

if analysis:
    st.success("اكتمل التحقق وحساب الواصفات بنجاح.")
    st.caption(f"وقت التحليل: {analysis['created_at']} · طول التسلسل: {len(analysis['sequence'])} amino acids")
    st.code(analysis["sequence"], language=None)

    overview_tab, descriptor_tab, evidence_tab, ai_tab, verification_tab, report_tab = st.tabs(
        ["نظرة عامة", "الخصائص المحسوبة", "الأدلة العلمية", "التفسير الذكي", "التحقق والحوكمة", "التقرير وسجل التنفيذ"]
    )

    with overview_tab:
        st.subheader("ملخص التحليل")
        c1, c2, c3, c4, c5 = st.columns(5)
        values = analysis["descriptors"]
        c1.metric("Molecular weight", f"{values['Molecular weight (Da)']:.2f} Da")
        c2.metric("Theoretical pI", f"{values['Theoretical pI']:.2f}")
        c3.metric("Aromaticity", f"{values['Aromaticity']:.3f}")
        c4.metric("Instability index", f"{values['Instability index']:.2f}")
        c5.metric("GRAVY", f"{values['GRAVY']:.3f}")
        st.info("النتائج أعلاه حسابات مشتقة من التسلسل، وليست قياسات مخبرية أو تنبؤات بالنشاط أو السلامة.")
        st.markdown("**حالة المكونات**")
        status_cols = st.columns(3)
        status_cols[0].success("التحقق والحساب: مكتمل")
        status_cols[1].warning("الأدلة المرجعية: غير موصولة")
        status_cols[2].info("التفسير الذكي: " + ("مفعّل اختيارياً" if enable_ai else "غير مطلوب"))

    with descriptor_tab:
        st.subheader("الخصائص الفيزيائية والكيميائية")
        descriptor_rows = [
            {
                "الخاصية": DESCRIPTOR_HELP[name][0],
                "المعرف العلمي": name,
                "القيمة": f"{value:.6g}",
                "الوحدة / النوع": DESCRIPTOR_HELP[name][1],
                "التوضيح": DESCRIPTOR_HELP[name][2],
            }
            for name, value in values.items()
        ]
        st.dataframe(descriptor_rows, hide_index=True, use_container_width=True)
        st.caption("المصدر الحسابي: Biopython ProtParam. تعتمد القيم على التسلسل وإصدار المكتبة.")
        st.download_button(
            "تنزيل الواصفات CSV",
            data=_make_csv(values),
            file_name="amp_trust_descriptors.csv",
            mime="text/csv",
        )
        st.warning("مؤشر عدم الاستقرار وGRAVY وpI لا تثبت وحدها النشاط الحيوي أو الثبات داخل الجسم أو السلامة.")

    with evidence_tab:
        st.subheader("الأدلة والمصادر المرجعية")
        st.warning("لم يتم توصيل استرجاع الأدلة في هذا النموذج الأولي.")
        st.write(
            "لم يتم تنفيذ استرجاع مباشر من APD أو DBAASP أو CAMP في هذه النسخة. "
            "لذلك لا توجد قيم MIC أو MBC معروضة لهذا التحليل."
        )
        st.markdown(
            "- APD/APD6: https://aps.unmc.edu/AP  \n"
            "- DBAASP: https://www.dbaasp.org/  \n"
            "- CAMP: http://www.camp.bicnirrh.res.in/"
        )
        st.caption("لا يُعد غياب سجل أو قياس في مصدر متاح دليلاً على عدم النشاط أو السلامة.")

    with ai_tab:
        st.subheader("تفسير مساعد عبر Cent AI")
        st.info("التفسير اللغوي ليس نتيجة تجريبية ولا تقييماً مستقلاً للفعالية أو السمية أو السلامة.")
        if not enable_ai:
            st.caption("فعّل خيار Cent AI من الشريط الجانبي أولاً. لن يُرسل أي تسلسل تلقائياً.")
        else:
            if st.button("اطلب تفسيراً وصفياً", type="primary", key="request_ai_explanation"):
                try:
                    from cent_ai import explain_descriptors
                    with st.spinner("جارٍ طلب تفسير وصفي من Cent AI..."):
                        explanation, request_cost = explain_descriptors(analysis["sequence"], values)
                    st.session_state["ai_text"] = explanation
                    st.session_state["ai_error"] = None
                    st.session_state["ai_cost"] = request_cost
                except Exception as exc:
                    st.session_state["ai_text"] = None
                    st.session_state["ai_error"] = f"{type(exc).__name__}: تعذر إكمال طلب التفسير. تحقق من إعدادات Cent AI والاتصال."
            if st.session_state.get("ai_error"):
                st.error(st.session_state["ai_error"])
            if st.session_state.get("ai_text"):
                st.markdown(st.session_state["ai_text"])
                if st.session_state.get("ai_cost") is not None:
                    st.caption("التكلفة التي أبلغت عنها الخدمة: $" + str(st.session_state["ai_cost"]))
                st.caption("تم توليد هذا النص بواسطة Cent AI؛ راجعه علمياً قبل الاستشهاد به أو اعتماده.")

    with verification_tab:
        st.subheader("التحقق والحوكمة")
        checks = [
            ("اجتياز فحص التسلسل", True, "تم قبول الرموز القياسية والطول المدعوم."),
            ("اكتمال الواصفات الخمس", set(values) == set(DESCRIPTOR_HELP), "تم إنتاج جميع الواصفات المتوقعة."),
            ("القيم الحسابية منتهية", all(math.isfinite(v) for v in values.values()), "تم فحص القيم عددياً."),
            ("الفصل بين الحسابات والأدلة", True, "لا تُعرض بيانات تجريبية غير مسترجعة."),
        ]
        for label, passed, detail in checks:
            (st.success if passed else st.error)(f"{'✓' if passed else '✕'} {label} — {detail}")
        st.warning("لا تتضمن النسخة الحالية مدققاً دلالياً مستقلاً يثبت صحة كل ادعاء في النص المولد بواسطة الذكاء الاصطناعي.")
        st.caption("الحالة: مراجعة بشرية مطلوبة قبل استخدام التقرير في استنتاج علمي.")

    with report_tab:
        st.subheader("التقرير وسجل التنفيذ")
        report = _make_report(analysis, st.session_state.get("ai_text"))
        st.download_button(
            "تنزيل التقرير Markdown",
            data=report.encode("utf-8"),
            file_name="amp_trust_analysis_report.md",
            mime="text/markdown",
            type="primary",
        )
        st.markdown("**سجل المراحل المنفذة فعلياً**")
        st.dataframe(
            [
                {
                    "المرحلة": event["stage"],
                    "الحالة": event["status"],
                    "المدة (ms)": round(event["duration_ms"], 2),
                }
                for event in analysis["events"]
            ],
            hide_index=True,
            use_container_width=True,
        )
        st.caption("السجل خاص بجلسة Streamlit الحالية ولا يُحفظ في قاعدة بيانات دائمة.")
        with st.expander("عرض محتوى التقرير"):
            st.markdown(report)

else:
    with st.container(border=True):
        st.subheader("ابدأ بتحليل تسلسل")
        st.write("أدخل تسلسلاً صحيحاً ثم اضغط «تحقق واحسب الخصائص» لعرض النتائج.")
        col_a, col_b, col_c = st.columns(3)
        col_a.metric("محرك الواصفات", "ProtParam")
        col_b.metric("عدد الواصفات", "5")
        col_c.metric("حالة الأدلة", "غير موصولة")
        st.caption("يمكنك استخدام النسخة الحالية دون Cent AI؛ الحسابات الأساسية لا تعتمد على خدمة خارجية.")

st.divider()
st.caption(
    "AMP-Trust Pharmacy · Research prototype · Biopython ProtParam · "
    "Optional Cent AI explanation · Human scientific review required"
)
