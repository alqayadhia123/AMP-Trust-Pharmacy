from __future__ import annotations

from src.verification.descriptor_verifier import verify_descriptor_output


DESCRIPTORS = {
    "Molecular weight (Da)": 1000.0,
    "Theoretical pI": 6.5,
    "Aromaticity": 0.1,
    "Instability index": 20.0,
    "GRAVY": -0.2,
}


def test_positive_biological_claim_is_flagged():
    result = verify_descriptor_output(DESCRIPTORS, "The peptide is effective.")

    assert result["status"] == "REVIEW_REQUIRED"
    assert result["checks"]["no_flagged_positive_biological_claims"] is False
    assert result["report_approval"] == "BLOCKED_PENDING_HUMAN_REVIEW"


def test_negation_in_previous_sentence_does_not_hide_positive_claim():
    result = verify_descriptor_output(
        DESCRIPTORS,
        "No experimental evidence is linked. The peptide is effective.",
    )

    assert result["checks"]["no_flagged_positive_biological_claims"] is False
    assert result["status"] == "REVIEW_REQUIRED"


def test_numeric_descriptor_mismatch_is_flagged():
    result = verify_descriptor_output(DESCRIPTORS, "Molecular weight: 1200 Da.")

    assert result["checks"]["ai_numeric_claims_consistent"] is False
    assert result["status"] == "REVIEW_REQUIRED"


def test_unlinked_mic_value_is_flagged():
    result = verify_descriptor_output(DESCRIPTORS, "MIC: 8 ug/mL.")

    assert result["checks"]["no_unverified_mic_mbc_values"] is False
    assert result["status"] == "REVIEW_REQUIRED"


def test_boolean_descriptor_is_not_accepted_as_numeric():
    descriptors = {**DESCRIPTORS, "GRAVY": True}
    result = verify_descriptor_output(descriptors)

    assert result["checks"]["descriptor_values_finite"] is False
    assert result["status"] == "REVIEW_REQUIRED"


def test_missing_descriptor_is_flagged():
    descriptors = {key: value for key, value in DESCRIPTORS.items() if key != "GRAVY"}
    result = verify_descriptor_output(descriptors)

    assert result["checks"]["descriptor_keys_complete"] is False
    assert result["status"] == "REVIEW_REQUIRED"
