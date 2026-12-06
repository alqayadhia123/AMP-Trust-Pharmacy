from __future__ import annotations

import hashlib
import json

from src.reporting.evidence_passport import create_evidence_passport


def _analysis():
    return {
        "sequence": "ACDEFGHIK",
        "created_at": "2026-11-23 20:00:00 UTC",
        "workflow_type": "BOUNDED_DETERMINISTIC_WORKFLOW",
        "descriptors": {
            "Molecular weight (Da)": 1000.0,
            "Theoretical pI": 6.5,
            "Aromaticity": 0.1,
            "Instability index": 20.0,
            "GRAVY": -0.2,
        },
        "verification": {
            "status": "PASSED",
            "report_approval": "HUMAN_REVIEW_REQUIRED",
            "issues": [],
        },
    }


def test_passport_records_computation_and_does_not_claim_experimental_evidence():
    passport = create_evidence_passport(_analysis())

    assert passport["record_type"] == "COMPUTATIONAL_ANALYSIS_PASSPORT"
    assert passport["sequence"]["length_amino_acids"] == 9
    assert passport["sequence"]["sha256"] == hashlib.sha256(b"ACDEFGHIK").hexdigest()
    assert passport["sequence"]["raw_sequence_included"] is False
    assert passport["experimental_evidence"]["status"] == "NOT_LINKED"
    assert passport["experimental_evidence"]["mic_records"] == []
    assert passport["computation"]["engine"] == "Biopython ProtParam"
    assert passport["verification"]["status"] == "PASSED"
    assert passport["ai_interpretation"]["requested"] is False
    assert passport["ai_interpretation"]["verification_status"] == "NOT_REQUESTED"
    assert "passport_sha256" in passport


def test_passport_fingerprint_is_reproducible_and_detects_content_changes():
    passport = create_evidence_passport(_analysis())
    fingerprint = passport.pop("passport_sha256")
    canonical = json.dumps(
        passport, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False
    ).encode("utf-8")

    assert hashlib.sha256(canonical).hexdigest() == fingerprint

    passport["experimental_evidence"]["status"] = "VERIFIED"
    altered = json.dumps(
        passport, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False
    ).encode("utf-8")
    assert hashlib.sha256(altered).hexdigest() != fingerprint


def test_passport_rejects_non_finite_descriptor_values():
    analysis = _analysis()
    analysis["descriptors"]["GRAVY"] = float("nan")

    import pytest
    with pytest.raises(ValueError):
        create_evidence_passport(analysis)
