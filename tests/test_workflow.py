import pytest

from src.workflow.orchestrator import run_analysis_workflow, verify_ai_stage


def test_workflow_runs_normalize_validate_calculate_and_verify():
    result = run_analysis_workflow(">pep_1\nACDEFGHIK")

    assert result["sequence"] == "ACDEFGHIK"
    assert len(result["descriptors"]) == 5
    assert [event["stage"] for event in result["events"]] == [
        "Normalize input",
        "Validate sequence",
        "Calculate descriptors",
        "Verify computed outputs",
    ]
    assert result["verification"]["status"] == "PASSED"


@pytest.mark.parametrize("raw", ["", "A", "ACDX", ">one\nACDE\n>two\nFGHI"])
def test_workflow_rejects_invalid_or_unsupported_input(raw):
    with pytest.raises(ValueError):
        run_analysis_workflow(raw)


def test_ai_numeric_mismatch_requires_human_review():
    result = run_analysis_workflow("ACDEFGHIK")
    expected = result["descriptors"]["GRAVY"]

    verification = verify_ai_stage(
        result,
        f"GRAVY: {expected + 0.7:.2f}",
    )

    assert verification["status"] == "REVIEW_REQUIRED"
    assert verification["report_approval"] == "BLOCKED_PENDING_HUMAN_REVIEW"
    assert any("تعارض رقمي" in issue for issue in verification["issues"])


def test_ai_rounded_numeric_value_is_accepted_with_precision_tolerance():
    result = run_analysis_workflow("ACDEFGHIK")
    expected = result["descriptors"]["GRAVY"]

    verification = verify_ai_stage(result, f"GRAVY: {expected:.2f}")

    assert verification["status"] == "PASSED"


def test_ai_cannot_introduce_unreferenced_numeric_mic_or_mbc():
    result = run_analysis_workflow("ACDEFGHIK")

    verification = verify_ai_stage(result, "MIC: 8 µg/mL")

    assert verification["status"] == "REVIEW_REQUIRED"
    assert verification["checks"]["no_unverified_mic_mbc_values"] is False


def test_ai_positive_activity_claim_is_flagged_for_review():
    result = run_analysis_workflow("ACDEFGHIK")

    verification = verify_ai_stage(result, "This peptide is antimicrobial and active against bacteria.")

    assert verification["status"] == "REVIEW_REQUIRED"
    assert verification["checks"]["no_flagged_positive_biological_claims"] is False


def test_ai_explicit_negative_limit_statement_is_not_flagged_as_positive_claim():
    result = run_analysis_workflow("ACDEFGHIK")

    verification = verify_ai_stage(
        result,
        "These descriptors do not establish antimicrobial activity or safety.",
    )

    assert verification["checks"]["no_flagged_positive_biological_claims"] is True


def test_workflow_identifies_itself_as_bounded_and_deterministic():
    result = run_analysis_workflow("ACDEFGHIK")

    assert result["workflow_type"] == "BOUNDED_DETERMINISTIC_WORKFLOW"
