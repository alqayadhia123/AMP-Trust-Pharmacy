from __future__ import annotations

import pytest

from src.preprocessing.evidence_audit import audit_uploaded_evidence


VALID_CSV = (
    "peptide_sequence,MIC (ug/mL),mic_unit,organism,strain,assay_method,source_record_id\n"
    "ACDEFGHIK,>32,ug/mL,E. coli,ATCC 25922,broth microdilution,DBAASP-1\n"
    "LMNPQRSTV,4,ug/mL,S. aureus,ATCC 29213,broth microdilution,DBAASP-2\n"
).encode()


def test_audit_preserves_mic_qualifier_and_reports_hash():
    result = audit_uploaded_evidence("measurements.csv", VALID_CSV)

    assert result["row_count"] == 2
    assert result["rows_with_complete_context_and_parseable_values"] == 2
    assert result["rows_needing_review"] == 0
    assert result["preview_rows"][0]["mic_raw"] == ">32"
    assert result["preview_rows"][0]["mic_operator"] == ">"
    assert result["preview_rows"][0]["mic_numeric_component"] == 32.0
    assert len(result["sha256"]) == 64
    assert result["scientific_validation"] == "NOT_PERFORMED"
    assert result["audit_status"] == "STRUCTURE_AND_CONTEXT_COMPLETE_HUMAN_REVIEW_REQUIRED"


def test_audit_flags_missing_context_invalid_mic_and_invalid_sequence():
    content = (
        "sequence,mic,unit,organism,assay_method,source\n"
        "ACDX,unknown,,,,\n"
    ).encode()

    result = audit_uploaded_evidence("incomplete.csv", content)

    assert result["rows_needing_review"] == 1
    assert result["invalid_mic_values"] == 1
    assert result["invalid_or_ambiguous_sequences"] == 1
    assert result["audit_status"] == "INCOMPLETE_CONTEXT_OR_INVALID_ROWS_HUMAN_REVIEW_REQUIRED"
    assert "unit" in result["preview_rows"][0]["missing_context_fields"]


def test_audit_detects_duplicate_sequences_without_claiming_duplicate_evidence():
    content = (
        "sequence,mic,unit,organism,assay_method,source\n"
        "ACDE,4,ug/mL,E. coli,method A,record 1\n"
        "ACDE,8,ug/mL,E. coli,method B,record 2\n"
    ).encode()

    result = audit_uploaded_evidence("duplicates.csv", content)

    assert result["duplicate_sequence_groups"] == 1
    assert result["duplicate_rows"][0]["count"] == 2


@pytest.mark.parametrize(
    ("filename", "content", "message"),
    [
        ("data.xlsx", b"a,b\n1,2\n", "CSV أو TSV"),
        ("empty.csv", b"", "فارغ"),
        ("headers.csv", b"a,b\n", "عناوين فقط"),
        ("bad.csv", b"\xff\xfe", "UTF-8"),
    ],
)
def test_audit_rejects_unsupported_or_unreadable_files(filename, content, message):
    with pytest.raises(ValueError, match=message):
        audit_uploaded_evidence(filename, content)


def test_audit_rejects_files_over_size_limit():
    from src.preprocessing.evidence_audit import MAX_UPLOAD_BYTES

    with pytest.raises(ValueError, match="10 MiB"):
        audit_uploaded_evidence("large.csv", b"x" * (MAX_UPLOAD_BYTES + 1))
