import re

import streamlit as st
from Bio.SeqUtils.ProtParam import ProteinAnalysis

STANDARD_AA = set("ACDEFGHIKLMNPQRSTVWY")
MAX_LENGTH = 500


def normalize_sequence(raw: str) -> str:
    """Normalize pasted FASTA-like sequence text to a compact uppercase sequence."""
    lines = [
        line.strip()
        for line in raw.splitlines()
        if line.strip() and not line.lstrip().startswith(">")
    ]
    return re.sub(r"\s+", "", "".join(lines)).upper()


def validate_sequence(sequence: str) -> tuple[bool, str]:
    if not sequence:
        return False, "أدخل تسلسل ببتيد أولاً."
    if len(sequence) < 2:
        return False, "يجب أن يتكون التسلسل من حمضين أمينيين على الأقل."
    if len(sequence) > MAX_LENGTH:
        return False, f"الحد الأقصى المسموح به هو {MAX_LENGTH} حمضاً أمينياً."
    invalid = sorted(set(sequence) - STANDARD_AA)
    if invalid:
        return False, "رموز غير مدعومة: " + ", ".join(invalid)
    return True, ""


def calculate_descriptors(sequence: str) -> dict[str, float]:
    analysis = ProteinAnalysis(sequence)
    return {
        "Molecular weight (Da)": analysis.molecular_weight(),
        "Theoretical pI": analysis.isoelectric_point(),
        "Aromaticity": analysis.aromaticity(),
        "Instability index": analysis.instability_index(),
        "GRAVY": analysis.gravy(),
    }


st.set_page_config(page_title="AMP-Trust Pharmacy", page_icon="🧬", layout="centered")
st.title("🧬 AMP-Trust Pharmacy")
st.subheader("Antimicrobial Peptide Sequence Explorer")
st.write(
    "أدخل تسلسل ببتيد باستخدام رموز الأحماض الأمينية القياسية "
    "لعرض فحوصات الجودة والخصائص الفيزيائية والكيميائية الأساسية."
)
st.info(
    "هذه نسخة أولية لفحص التسلسل وحساب الخصائص فقط. "
    "لا يتوفر في المستودع حالياً نموذج تنبؤ موثّق؛ لذلك لا يصدر التطبيق "
    "حكماً بالنشاط المضاد للميكروبات أو السلامة."
)

raw_sequence = st.text_area(
    "Peptide sequence",
    placeholder="KWKLFKKIGAVLKVL",
    height=120,
    help="يمكن لصق تسلسل خام أو FASTA؛ سيتم تجاهل سطر العنوان الذي يبدأ بعلامة >.",
)

if st.button("Analyze sequence", type="primary"):
    candidate = normalize_sequence(raw_sequence)
    valid, message = validate_sequence(candidate)
    if valid:
        st.session_state["analyzed_sequence"] = candidate
        st.session_state.pop("sequence_error", None)
    else:
        st.session_state.pop("analyzed_sequence", None)
        st.session_state["sequence_error"] = message

if st.session_state.get("sequence_error"):
    st.error(st.session_state["sequence_error"])

sequence = st.session_state.get("analyzed_sequence")
if sequence:
    descriptors = calculate_descriptors(sequence)
    st.success("اجتاز التسلسل فحص الرموز والطول.")
    st.code(sequence, language=None)
    st.caption(f"Sequence length: {len(sequence)} amino acids")
    col1, col2 = st.columns(2)
    col1.metric("Molecular weight", f"{descriptors['Molecular weight (Da)']:.2f} Da")
    col2.metric("Theoretical pI", f"{descriptors['Theoretical pI']:.2f}")
    col3, col4, col5 = st.columns(3)
    col3.metric("Aromaticity", f"{descriptors['Aromaticity']:.3f}")
    col4.metric("Instability index", f"{descriptors['Instability index']:.2f}")
    col5.metric("GRAVY", f"{descriptors['GRAVY']:.3f}")
    st.warning(
        "هذه مؤشرات حاسوبية وصفية وليست دليلاً على الفعالية أو السمية "
        "أو السلامة أو الصلاحية العلاجية. يلزم تقييم تجريبي مستقل."
    )
    st.subheader("تفسير بحثي مساعد عبر Cent AI")
    st.caption(
        "لا يُرسل التسلسل والواصفات إلى Cent AI إلا عند الضغط على الزر أدناه. "
        "المخرجات تفسير وصفي فقط وليست تنبؤاً بالنشاط أو السلامة."
    )
    if st.button("اطلب تفسيراً وصفياً من Cent AI"):
        try:
            from cent_ai import explain_descriptors
            with st.spinner("جارٍ طلب التفسير من Cent AI..."):
                explanation, request_cost = explain_descriptors(sequence, descriptors)
            st.markdown(explanation)
            if request_cost is not None:
                st.caption("Cent AI reported request cost: $" + request_cost)
        except RuntimeError as exc:
            st.error(str(exc))
        except Exception as exc:
            st.error(
                "تعذر إكمال طلب Cent AI. تحقق من إعداد المفتاح واسم النموذج "
                f"والاتصال. نوع الخطأ: {type(exc).__name__}"
            )

st.divider()
st.caption(
    "AMP-Trust Pharmacy · Research prototype · "
    "Biopython ProtParam descriptors · Optional Cent AI explanation"
)
