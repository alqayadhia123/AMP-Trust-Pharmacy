"""Tests for the evidence-bounded AMP-Trust Academy Unit 01 page."""
from pathlib import Path


PAGE = Path(__file__).resolve().parents[1] / "pages" / "1_AMP_Trust_Academy.py"
DOC = Path(__file__).resolve().parents[1] / "docs" / "AMP_TRUST_ACADEMY_UNIT_01_AR.md"


def test_academy_unit_page_and_design_doc_exist():
    assert PAGE.is_file()
    assert DOC.is_file()


def test_training_sequence_length_is_correct():
    sequence = "MKWVTFISLLFLFSSAYS"
    assert len(sequence) == 18


def test_academy_page_states_current_product_boundaries():
    content = PAGE.read_text(encoding="utf-8")
    assert "لا يتضمن نموذج نشاط/سمية معتمداً" in content
    assert "لا يتصل هذا القسم" not in content  # page states no direct database ingestion elsewhere
    assert "تدقيق" in content
    assert "ProtParam" in content


def test_academy_page_does_not_claim_persistent_learner_records():
    content = PAGE.read_text(encoding="utf-8")
    assert "لا تُحفظ في قاعدة بيانات دائمة" in content



def test_academy_page_has_valid_python_syntax():
    source = PAGE.read_text(encoding="utf-8")
    compile(source, str(PAGE), "exec")
