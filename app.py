"""AMP-Trust Pharmacy — evidence-aware peptide descriptor prototype."""
from __future__ import annotations

import csv
import io
import json
import time

import streamlit as st

from src.workflow.orchestrator import run_analysis_workflow, verify_ai_stage
from src.preprocessing.evidence_audit import audit_uploaded_evidence

DESCRIPTOR_HELP = {
    "Molecular weight (Da)": ("الوزن الجزيئي", "Da", "الكتلة الجزيئية المحسوبة من تسلسل الأحماض الأمينية."),
    "Theoretical pI": ("النقطة الأيزوكهربائية النظرية", "pH", "قيمة نظرية يكون عندها صافي الشحنة المحسوبة قريباً من الصفر."),
    "Aromaticity": ("الأروماتية", "نسبة", "نسبة الأحماض الأمينية العطرية وفق تعريف ProtParam."),
    "Instability index": ("مؤشر عدم الاستقرار", "قيمة حسابية", "مؤشر تسلسلي؛ لا يثبت الثبات داخل الجسم أو السلامة."),
    "GRAVY": ("متوسط المحبة/الكراهية للماء", "قيمة حسابية", "متوسط معامل hydropathy لبقايا التسلسل."),
}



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
    verification = analysis.get("verification", {})
    approval = verification.get("report_approval", "READY")
    report_status = (
        "مسودة محجوبة للمراجعة البشرية"
        if approval == "BLOCKED_PENDING_HUMAN_REVIEW"
        else "اجتاز الفحوص المحددة؛ المراجعة العلمية البشرية ما زالت مطلوبة"
    )
    issues = "\n".join(
        f"- {issue}" for issue in verification.get("issues", [])
    ) or "- لم تُرصد مشكلة ضمن نطاق الفحوص المحددة."
    events = "\n".join(
        f"- {event['stage']}: {event['status']} ({event['duration_ms']:.1f} ms) — {event.get('detail', '')}"
        for event in analysis["events"]
    )
    return f"""# AMP-Trust Pharmacy — تقرير تحليل تسلسل

- وقت التحليل: {analysis['created_at']}
- حالة التقرير: {report_status}
- طول التسلسل: {len(analysis['sequence'])} حمضاً أمينياً
- التسلسل: `{analysis['sequence']}`

## الواصفات المحسوبة

| الخاصية | القيمة | الوحدة/النوع |
|---|---:|---|
{rows}

## الأدلة التجريبية

لم يتم ربط مصادر APD/DBAASP/CAMP آلياً في هذه النسخة؛ لذلك لا تُعرض قيم MIC أو MBC تجريبية.

## التفسير الذكي

{ai_section}

## التحقق والحوكمة

{issues}

- نوع سير العمل: {analysis.get('workflow_type', 'غير محدد')}.
- تم التحقق من رموز التسلسل وطوله قبل الحساب.
- تم حساب الواصفات بواسطة Biopython/ProtParam.
- فحص الادعاءات النصية محدود بقواعد رقمية وعبارات محددة؛ لا يوجد تحقق دلالي شامل أو تحقق من صحة المراجع.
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
    try:
        result = run_analysis_workflow(raw_sequence)
        st.session_state["analysis"] = result
        st.session_state["ai_text"] = None
        st.session_state["ai_error"] = None
        st.session_state["ai_cost"] = None
    except ValueError as exc:
        st.session_state["analysis"] = None
        st.session_state["ai_text"] = None
        st.session_state["ai_error"] = None
        st.error(str(exc))
    except Exception as exc:
        st.session_state["analysis"] = None
        st.error(f"تعذر إكمال سير العمل. نوع الخطأ: {type(exc).__name__}")

analysis = st.session_state.get("analysis")

if analysis:
    st.success("اكتمل سير التحليل الحسابي الأساسي.")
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
        st.subheader("تدقيق ملف الأدلة التجريبية")
        st.write(
            "ارفع ملف CSV أو TSV تملكه لتدقيق بنيته وسياق قياسات MIC. "
            "لا يتصل هذا التبويب بقواعد APD6 أو DBAASP أو CAMP ولا ينشئ قياسات مفقودة."
        )
        uploaded_evidence = st.file_uploader(
            "ملف قياسات أو بيانات ببتيدات (CSV / TSV)",
            type=["csv", "tsv"],
            key="evidence_table_upload",
            help="UTF-8 فقط، بحد أقصى 10 MiB. يفضّل تضمين sequence وMIC وunit وorganism وassay_method وsource_record_id أو citation.",
        )
        if uploaded_evidence is not None:
            try:
                evidence_result = audit_uploaded_evidence(
                    uploaded_evidence.name,
                    uploaded_evidence.getvalue(),
                )
            except ValueError as exc:
                st.error(str(exc))
            else:
                st.warning(
                    "هذا فحص بنية واكتمال سياق فقط؛ لا يصادق على مصدر البيانات أو ترخيصها "
                    "ولا يثبت صحة القياس أو النشاط البيولوجي."
                )
                e1, e2, e3, e4 = st.columns(4)
                e1.metric("عدد السجلات", evidence_result["row_count"])
                e2.metric("سجلات مكتملة السياق", evidence_result["rows_with_complete_context_and_parseable_values"])
                e3.metric("سجلات تحتاج مراجعة", evidence_result["rows_needing_review"])
                e4.metric("مجموعات التسلسل المكرر", evidence_result["duplicate_sequence_groups"])
                st.caption(
                    f"قيم MIC غير القابلة للتحليل: {evidence_result['invalid_mic_values']} · "
                    f"تسلسلات غير قياسية/ملتبسة: {evidence_result['invalid_or_ambiguous_sequences']}"
                )
                if evidence_result["rows_needing_review"]:
                    st.error("توجد سجلات ناقصة السياق أو ذات قيم/تسلسلات غير صالحة؛ راجعها قبل أي تحليل لاحق.")
                else:
                    st.success("اكتمل فحص الحقول المطلوبة والقيم القابلة للتحليل؛ المراجعة العلمية للمصدر والقياسات ما زالت مطلوبة.")
                st.dataframe(evidence_result["preview_rows"], hide_index=True, use_container_width=True)
                with st.expander("تفاصيل التتبع والحقول"):
                    st.json({
                        "sha256": evidence_result["sha256"],
                        "column_mapping": evidence_result["column_mapping"],
                        "required_context_fields": evidence_result["required_context_fields"],
                        "scientific_validation": evidence_result["scientific_validation"],
                        "source_authentication": evidence_result["source_authentication"],
                        "license_review": evidence_result["license_review"],
                        "unit_harmonization": evidence_result["unit_harmonization"],
                        "persistence": evidence_result["persistence"],
                    })
                st.download_button(
                    "تنزيل تقرير تدقيق الملف JSON",
                    data=json.dumps(evidence_result, ensure_ascii=False, indent=2).encode("utf-8"),
                    file_name="amp_trust_evidence_audit.json",
                    mime="application/json",
                )
                st.caption(
                    "تُعالج البايتات في ذاكرة جلسة التطبيق دون كتابة الملف إلى قرص أو قاعدة بيانات "
                    "بواسطة وظيفة التدقيق هذه. راجع سياسة الاستضافة قبل رفع بيانات مقيدة."
                )
        else:
            st.info("لم يتم رفع ملف. يمكنك مواصلة تحليل التسلسل دون بيانات خارجية.")
        st.divider()
        st.subheader("مصادر قواعد البيانات")
        st.markdown(
            "- APD/APD6: https://aps.unmc.edu/AP  \n"
            "- DBAASP: https://dbaasp.org/  \n"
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
                ai_started = time.perf_counter()
                try:
                    from cent_ai import explain_descriptors
                    with st.spinner("جارٍ طلب تفسير وصفي من Cent AI..."):
                        explanation, request_cost = explain_descriptors(len(analysis["sequence"]), values)
                    analysis["events"].append({
                        "stage": "Cent AI interpretation",
                        "status": "نجاح",
                        "duration_ms": round((time.perf_counter() - ai_started) * 1000, 3),
                        "detail": "تم طلب التفسير صراحةً من المستخدم واستلام استجابة غير فارغة.",
                    })
                    verification = verify_ai_stage(analysis, explanation)
                    st.session_state["ai_text"] = explanation
                    st.session_state["ai_error"] = None
                    st.session_state["ai_cost"] = request_cost
                    if verification["status"] != "PASSED":
                        st.warning("اكتشف مدقق الأرقام تعارضاً أو قيمة MIC/MBC غير موثقة؛ لن يُعتمد التقرير النهائي قبل المراجعة البشرية.")
                except Exception as exc:
                    analysis["events"].append({
                        "stage": "Cent AI interpretation",
                        "status": "تعذر",
                        "duration_ms": round((time.perf_counter() - ai_started) * 1000, 3),
                        "detail": "تعذر إكمال الطلب؛ نتائج الحساب الأساسية محفوظة ولم تتأثر.",
                    })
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
        verification = analysis.get("verification", {})
        if verification.get("status") == "PASSED":
            st.success("اجتازت القيم الحسابية والفحوص الرقمية المنفذة.")
        elif verification.get("status") == "REVIEW_REQUIRED":
            st.error("التقرير محجوب عن الاعتماد النهائي حتى إتمام المراجعة البشرية.")
        else:
            st.info("لم يُطلب تفسير آلي؛ تم فحص اكتمال القيم الحسابية فقط.")
        for check_name, passed in verification.get("checks", {}).items():
            (st.success if passed else st.error)(f"{'✓' if passed else '✕'} {check_name}")
        if verification.get("issues"):
            st.markdown("**الملاحظات المكتشفة**")
            for issue in verification["issues"]:
                st.warning(issue)
        st.caption("نطاق المدقق الحالي: اكتمال الواصفات، سلامة القيم العددية، ومطابقة الأرقام المسماة في نص AI، ورصد قيم MIC/MBC الرقمية غير المرتبطة بسجل أدلة.")
        st.caption("فحص الادعاءات هنا قائم على قواعد وعبارات محددة، وليس فهماً دلالياً شاملاً أو مراجعة للمراجع العلمية.")
        st.warning("التحقق الدلالي الشامل من كل الادعاءات العلمية غير منفذ؛ المراجعة البشرية تظل إلزامية.")

    with report_tab:
        st.subheader("التقرير وسجل التنفيذ")
        report = _make_report(analysis, st.session_state.get("ai_text"))
        verification = analysis.get("verification", {})
        if verification.get("report_approval") == "BLOCKED_PENDING_HUMAN_REVIEW":
            st.error("هذه مسودة غير معتمدة: اكتُشف تعارض أو قيمة تجريبية رقمية غير موثقة. لا تستخدمها كتقرير نهائي.")
        st.download_button(
            "تنزيل مسودة التقرير Markdown" if verification.get("report_approval") == "BLOCKED_PENDING_HUMAN_REVIEW" else "تنزيل التقرير Markdown",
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
                    "التفاصيل": event.get("detail", ""),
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
