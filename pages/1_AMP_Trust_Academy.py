"""AMP-Trust Academy — Unit 01: interactive, evidence-bounded learning."""
from __future__ import annotations

import streamlit as st

UNIT_TITLE = "مدخل إلى الببتيدات المضادة للميكروبات ومنهجية AMP-Trust"
TRAINING_SEQUENCE = "MKWVTFISLLFLFSSAYS"
STANDARD_AA = set("ACDEFGHIKLMNPQRSTVWY")

st.set_page_config(
    page_title="AMP-Trust Academy | Unit 01",
    page_icon="🎓",
    layout="wide",
)

st.title("🎓 AMP-Trust Academy")
st.subheader(UNIT_TITLE)
st.caption(
    "الوحدة 01 · طلاب الصيدلة والباحثون المبتدئون · تعلم ذاتي تفاعلي · "
    "90 دقيقة · العربية مع المصطلحات الإنجليزية"
)

st.info(
    "هذه مساحة تعلم مستقلة عن نتائج التحليل البحثي. الاختبارات هنا تقيس فهم المتدرب؛ "
    "ولا تُعد نتائجها دليلاً على نشاط ببتيد أو سلامته أو فعاليته العلاجية."
)

with st.expander("أهداف التعلم ومخرجات الوحدة", expanded=True):
    st.markdown(
        """
        بنهاية الوحدة، يُتوقع من المتدرب أن يكون قادراً على:
        1. تعريف **Antimicrobial Peptides (AMPs)** وشرح أهميتها البحثية.
        2. وصف البنية العامة لسلاسل الأحماض الأمينية والخصائص الشائعة للببتيدات.
        3. شرح آليات عمل مقترحة، مع إدراك أنها ليست موحدة لكل الببتيدات.
        4. التمييز بين التحليل الحاسوبي والتنبؤ والتحقق التجريبي.
        5. تعريف **Minimum Inhibitory Concentration (MIC)** وذكر شروط تفسيرها.
        6. شرح نطاق AMP-Trust الحالي وحدوده دون نسبة وظائف غير منفذة إليه.
        """
    )
    st.markdown(
        "**معيار الإتقان المقترح:** 80% في الاختبار النهائي، وإكمال النشاط والتقرير الختامي."
    )

st.divider()
st.header("الدرس 1 — ما الببتيدات المضادة للميكروبات؟")
st.markdown(
    """
    **Antimicrobial Peptides (AMPs)** مجموعة متنوعة من الببتيدات التي تمتلك نشاطاً
    مضاداً لبعض الكائنات الدقيقة. توجد في كائنات حية متعددة، وتُدرس ضمن منظومات
    الدفاع المناعي الفطري (**Innate Immunity**) وفي سياق البحث عن وسائل جديدة
    لمواجهة العدوى.

    ليست جميع AMPs متشابهة في المصدر أو التركيب أو الطيف الميكروبي أو آلية العمل.
    كما أن وصف جزيء بأنه AMP لا يعني أنه دواء معتمد أو مرشح علاجي ناجح.
    """
)
st.markdown(
    """
    **لماذا تُدرس؟**
    - تنوع آلياتها المحتملة مقارنة ببعض المضادات التقليدية.
    - إمكان تفاعلها مع الأغشية أو أهداف داخل الخلايا.
    - احتمال تأثير بعضها في الاستجابة المناعية.
    - وجود تحديات بحثية مثل السمية للخلايا المضيفة، والتحلل الإنزيمي،
      والاستقرار، والتوافر الحيوي، وإيصال الجزيء.
    """
)

st.header("الدرس 2 — البنية والخصائص")
st.markdown(
    """
    تتكون السلسلة الببتيدية من أحماض أمينية (**Amino Acids**) ترتبط بروابط
    ببتيدية (**Peptide Bonds**). ومن الخصائص التي قد تُدرس حاسوبياً:
    """
)
st.table(
    [
        ["Length", "عدد بقايا الأحماض الأمينية في السلسلة."],
        ["Net charge", "المحصلة الكهربائية المقدرة وفق طريقة الحساب وظروفها."],
        ["Hydrophobicity", "مقياس ميل البقايا أو السطح الجزيئي إلى البيئات غير القطبية."],
        ["Amphipathicity", "توزع خصائص محبة للماء وكارهة للماء في الجزيء."],
        ["Secondary structure", "أنماط بنيوية مثل alpha-helix وbeta-sheet."],
    ],
    )
st.warning(
    "الشحنة الموجبة والكارهية للماء خصائص شائعة في كثير من AMPs، لكنها ليست شروطاً "
    "مطلقة. ولا تعني زيادة أي واصفة بالضرورة زيادة النشاط أو الانتقائية أو السلامة."
)

st.header("الدرس 3 — آليات العمل المحتملة")
st.markdown(
    """
    تشمل الآليات التي دُرست لبعض الببتيدات:
    - **Membrane disruption:** اضطراب الغشاء.
    - **Pore formation:** تكوين مسامات أو قنوات.
    - **Intracellular targeting:** التأثير في أهداف داخل الخلية.
    - **Immunomodulation:** تعديل بعض الاستجابات المناعية.

    ومن النماذج التفسيرية لاضطراب الأغشية: **barrel-stave**, **toroidal pore**،
    و**carpet model**. هذه نماذج تفسيرية وليست وصفاً ينطبق على كل AMP.
    لا يثبت تسلسل الببتيد أو حساب واصفاته وحده آلية عمله؛ يلزم لذلك دليل تجريبي
    مناسب.
    """
)

st.header("الدرس 4 — الحساب والتنبؤ والتحقق التجريبي")
st.markdown(
    """
    | المستوى | ما الذي يقدمه؟ | ما الذي لا يثبته وحده؟ |
    |---|---|---|
    | Computational analysis | حساب خصائص من التسلسل أو تدقيق البيانات | نشاط مضاد للميكروبات أو سلامة |
    | Prediction | تقدير صادر عن نموذج محدد ومدروس | حقيقة تجريبية أو فعالية سريرية |
    | Experimental validation | قياسات مخبرية ضمن بروتوكول محدد | لا تعمم خارج ظروف الاختبار تلقائياً |

    يجب أن يذكر أي تقرير مصدر البيانات، وإصدار الأداة، وطريقة الحساب، وحدود التفسير.
    غياب قياس السمية لا يعني أن الببتيد آمن، وغياب قياس النشاط لا يعني أنه غير نشط.
    """
)

st.header("الدرس 5 — MIC وسياق القياس")
st.markdown(
    """
    **Minimum Inhibitory Concentration (MIC)** هو أقل تركيز من مادة مضادة للميكروبات
    يمنع النمو المرئي للكائن الدقيق تحت شروط اختبار محددة. من وحداته الشائعة
    **µg/mL** و**µM**.

    لا تقارن قياسات MIC قبل مراجعة الكائن والسلالة، وطريقة الاختبار، ووسط النمو،
    ومدة الحضانة، والوحدة، ومصدر القياس. لا يجوز تحويل قيمة MIC إلى حكم سريري
    أو مقارنة علاجية دون إطار معياري مناسب. ولا تُعامل قيمة مشتقة حسابياً كأنها
    قياس مخبري.
    """
)

st.divider()
st.header("النشاط التطبيقي — من التسلسل إلى السؤال البحثي")
st.caption("التسلسل التالي مثال تعليمي اصطناعي لا يُقدَّم على أنه AMP معروف أو نشط.")
st.code(TRAINING_SEQUENCE, language="text")
st.write(f"الطول المحسوب برمجياً: **{len(TRAINING_SEQUENCE)} residue(s)**")
invalid = sorted(set(TRAINING_SEQUENCE) - STANDARD_AA)
if not invalid:
    st.success("جميع الرموز في التسلسل تنتمي إلى مجموعة الأحماض الأمينية القياسية ذات الرموز الأحادية.")
else:
    st.error(f"رموز خارج المجموعة القياسية: {', '.join(invalid)}")

activity_questions = [
    {
        "question": "كم عدد الأحماض الأمينية في التسلسل التعليمي؟",
        "options": ["17", "18", "19", "20"],
        "answer": "18",
        "explanation": "الطول المحسوب للسلسلة هو 18 بقايا.",
    },
    {
        "question": "هل صحة رموز التسلسل تثبت أنه AMP نشط؟",
        "options": ["نعم", "لا"],
        "answer": "لا",
        "explanation": "التحقق من الأبجدية والطول فحص شكلي، وليس اختبار نشاط بيولوجي.",
    },
    {
        "question": "ما الدليل المناسب لقياس MIC؟",
        "options": [
            "حساب الشحنة وحده",
            "اختبار مخبري موثق تحت شروط محددة",
            "تفسير لغوي مولد آلياً",
        ],
        "answer": "اختبار مخبري موثق تحت شروط محددة",
        "explanation": "MIC قياس تجريبي يتأثر بالكائن والسلالة والمنهج وظروف الاختبار.",
    },
    {
        "question": "هل الشحنة الموجبة تثبت السلامة للخلايا البشرية؟",
        "options": ["نعم", "لا"],
        "answer": "لا",
        "explanation": "تقييم السلامة يحتاج بيانات سمية وانتقائية مناسبة؛ الشحنة وحدها لا تكفي.",
    },
]

with st.form("unit01_activity"):
    activity_answers = {}
    for index, item in enumerate(activity_questions):
        activity_answers[index] = st.radio(
            f"{index + 1}. {item['question']}",
            item["options"],
            key=f"u01_activity_{index}",
        )
    activity_submitted = st.form_submit_button("تصحيح النشاط")
if activity_submitted:
    activity_score = sum(
        activity_answers[i] == item["answer"]
        for i, item in enumerate(activity_questions)
    )
    st.metric("نتيجة النشاط", f"{activity_score} / {len(activity_questions)}")
    for index, item in enumerate(activity_questions):
        correct = activity_answers[index] == item["answer"]
        (st.success if correct else st.error)(
            f"{index + 1}. {'صحيح' if correct else 'الإجابة الصحيحة: ' + item['answer']} — "
            f"{item['explanation']}"
        )

st.divider()
st.header("اختبار نهاية الوحدة")
final_questions = [
    {
        "q": "ما الوصف الأدق لـ AMPs؟",
        "options": [
            "كلها أدوية معتمدة",
            "مجموعة متنوعة من الببتيدات ذات نشاط ضد بعض الكائنات الدقيقة",
            "كلها بروتينات طويلة",
        ],
        "a": 1,
        "why": "هي مجموعة متنوعة ولا يعني وصفها بأنها AMP أنها معتمدة سريرياً.",
    },
    {
        "q": "أي عبارة عن الشحنة الموجبة صحيحة؟",
        "options": [
            "شرط مطلق لكل AMP",
            "خاصية شائعة وليست قاعدة مطلقة",
            "دليل كافٍ على النشاط",
        ],
        "a": 1,
        "why": "تختلف AMPs في خصائصها، ولا تكفي الشحنة لإثبات النشاط.",
    },
    {
        "q": "ما الذي تقيسه MIC؟",
        "options": [
            "أقل تركيز يمنع النمو المرئي في شروط محددة",
            "الجرعة العلاجية للإنسان",
            "سمية المادة للخلايا البشرية",
        ],
        "a": 0,
        "why": "MIC مقياس تثبيط نمو ميكروبي ضمن اختبار وظروف محددة.",
    },
    {
        "q": "ما الذي يدعم إثبات آلية عمل ببتيد معين؟",
        "options": [
            "التسلسل وحده",
            "الشحنة وحدها",
            "تجارب آلية وأدلة مناسبة",
        ],
        "a": 2,
        "why": "الآلية المحددة تحتاج تحققاً تجريبياً مناسباً.",
    },
    {
        "q": "ماذا تعني نتيجة تحليل حاسوبي إيجابية؟",
        "options": [
            "إثبات الفعالية العلاجية",
            "نتيجة ضمن نطاق الطريقة وتحتاج تفسيراً وتحققاً",
            "إثبات السلامة",
        ],
        "a": 1,
        "why": "لا تتحول النتيجة الحاسوبية إلى إثبات بيولوجي أو سريري تلقائياً.",
    },
    {
        "q": "هل تجوز مقارنة قيمتي MIC دون توحيد الوحدات ومراجعة ظروف القياس؟",
        "options": ["نعم دائماً", "لا"],
        "a": 1,
        "why": "تتطلب المقارنة مراجعة الوحدات والكائن والسلالة والمنهج والظروف.",
    },
    {
        "q": "ما الوصف الصحيح لنطاق AMP-Trust الحالي؟",
        "options": [
            "نظام يثبت النشاط والسمية",
            "إطار حاسوبي أولي لتحليل تسلسلات وواصفات وتدقيق بيانات مقدمة من المستخدم",
            "قاعدة بيانات متصلة تلقائياً بكل قواعد AMP",
        ],
        "a": 1,
        "why": "التطبيق الحالي يحسب خمس واصفات ProtParam ويدقق ملفات يرفعها المستخدم؛ لا يتضمن نموذج نشاط/سمية معتمداً أو اتصالاً مباشراً بقواعد AMP.",
    },
    {
        "q": "كيف تتعامل علمياً مع بيانات لا يُعرف مصدرها أو ترخيصها؟",
        "options": [
            "استخدامها كحقيقة منشورة",
            "تخمين مصدرها",
            "تسجيل فجوة المصدر والترخيص وتعليق الاستنتاجات التي تعتمد عليها",
        ],
        "a": 2,
        "why": "المصدر والترخيص وسياق القياس شروط أساسية للتتبع وإعادة الاستخدام.",
    },
]

with st.form("unit01_final_assessment"):
    selected = []
    for index, item in enumerate(final_questions):
        selected.append(
            st.radio(
                f"{index + 1}. {item['q']}",
                item["options"],
                index=None,
                key=f"u01_final_{index}",
            )
        )
    final_submitted = st.form_submit_button("تسليم الاختبار")
if final_submitted:
    if any(answer is None for answer in selected):
        st.warning("أجب عن جميع الأسئلة قبل التسليم.")
    else:
        score = sum(
            item["options"].index(selected[i]) == item["a"]
            for i, item in enumerate(final_questions)
        )
        percent = round(score / len(final_questions) * 100)
        st.metric("نتيجة الاختبار النهائي", f"{score} / {len(final_questions)}", f"{percent}%")
        if percent >= 80:
            st.success("اجتياز الاختبار وفق حد هذه الوحدة (80%؛ أي 7 إجابات صحيحة على الأقل من 8).")
        else:
            st.warning("لم يتحقق حد الاجتياز. راجع الدروس وأعد المحاولة.")
        with st.expander("مراجعة الإجابات والتفسيرات"):
            for index, item in enumerate(final_questions):
                correct = item["options"].index(selected[index]) == item["a"]
                st.markdown(
                    f"**{index + 1}. {'صحيح' if correct else 'غير صحيح'}**  "
                    f"الإجابة: {item['options'][item['a']]}  \n{item['why']}"
                )

st.divider()
st.header("المهمة الختامية — ملف الإنجاز")
st.markdown(
    """
    أنشئ تقريراً من صفحة واحدة بعنوان **AMP Candidate: Initial Computational Assessment**،
    يتضمن:
    1. وصف التسلسل ومصدره.
    2. الطول وصحة الرموز.
    3. الخصائص الحاسوبية التي حُسبت فعلياً مع اسم الأداة وإصدارها.
    4. القياسات التجريبية المتاحة ومصدرها ووحداتها وسياقها، أو التصريح بعدم توفرها.
    5. الاستنتاجات التي تسمح بها البيانات.
    6. القيود والأسئلة التي تحتاج إلى تحقق إضافي.
    """
)
report_template = """# AMP Candidate: Initial Computational Assessment

## 1. Sequence and provenance
- Sequence identifier:
- Sequence source / accession / citation:
- Permission or license status:

## 2. Sequence quality
- Sequence:
- Length:
- Alphabet validation:
- Ambiguous or invalid symbols:

## 3. Computational descriptors
- Tool and version:
- Descriptors actually calculated:
- Interpretation limits:

## 4. Experimental evidence
- Organism and strain:
- Assay method and conditions:
- MIC value and unit:
- Source record / citation:
- If unavailable, state: No verified experimental measurement available.

## 5. Evidence-bounded interpretation
- What the data support:
- What the data do not support:

## 6. Limitations and next validation steps
- Provenance / license gaps:
- Experimental activity validation:
- Host-cell toxicity / selectivity validation:
- Other uncertainties:
"""
st.download_button(
    "تنزيل قالب تقرير المهمة الختامية",
    data=report_template.encode("utf-8"),
    file_name="AMP_Trust_Unit01_Assessment_Template.md",
    mime="text/markdown",
)

st.header("نطاق AMP-Trust — ما هو منفذ وما ليس منفذاً")
st.success(
    "المنفذ في النموذج الحالي: تطبيع/التحقق من تسلسل ضمن حدود التطبيق، "
    "حساب خمس واصفات عبر Biopython ProtParam، وتدقيق بنية ملف CSV/TSV يقدمه المستخدم."
)
st.warning(
    "غير منفذ أو غير مثبت: نموذج نشاط مضاد للميكروبات معتمد، نموذج سمية معتمد، "
    "تحقق تجريبي، اتصال مباشر بقواعد APD6/DBAASP/CAMP، توثيق ترخيص آلي، "
    "أو سجل تعلم دائم للمتدرب. لا تعرض هذه الوحدة أياً منها على أنه وظيفة متاحة."
)
st.caption(
    "تقدم الوحدة والنتائج التعليمية لا تُحفظ في قاعدة بيانات دائمة؛ "
    "إعادة تحميل الجلسة قد تعيد ضبط الحالة."
)

st.header("مراجع للقراءة")
st.markdown(
    """
    1. Brogden, K. A. (2005). **Antimicrobial peptides: Pore formers or metabolic inhibitors in bacteria?**
       *Nature Reviews Microbiology, 3*, 238–250.
       https://doi.org/10.1038/nrmicro1098
    2. Hancock, R. E. W., & Sahl, H.-G. (2006). **Antimicrobial and host-defense peptides as new anti-infective therapeutic strategies.**
       *Nature Biotechnology, 24*, 1551–1557.
       https://doi.org/10.1038/nbt1267
    3. Jenssen, H., Hamill, P., & Hancock, R. E. W. (2006). **Peptide antimicrobial agents.**
       *Clinical Microbiology Reviews, 19*(3), 491–511.
       https://doi.org/10.1128/CMR.00056-05

    تُستخدم هذه المراجع كبداية تعليمية. يجب الرجوع إلى النص الكامل والتحقق من بيانات النشر
    قبل استخدامها في بحث أكاديمي أو الاستشهاد التفصيلي.
    """
)
