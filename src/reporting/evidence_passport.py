"""Reproducible, evidence-bounded passport for one peptide analysis."""
from __future__ import annotations

import hashlib
import json
from typing import Any

import Bio


def create_evidence_passport(analysis: dict[str, Any]) -> dict[str, Any]:
    """Create a downloadable provenance record without exposing the raw sequence."""
    sequence = analysis["sequence"]
    verification = analysis.get("verification", {})
    payload: dict[str, Any] = {
        "schema_version": "1.0",
        "product": "AMP-Trust Pharmacy",
        "record_type": "COMPUTATIONAL_ANALYSIS_PASSPORT",
        "created_at_utc": analysis["created_at"],
        "sequence": {
            "length_amino_acids": len(sequence),
            "sha256": hashlib.sha256(sequence.encode("ascii")).hexdigest(),
            "raw_sequence_included": False,
        },
        "computation": {
            "engine": "Biopython ProtParam",
            "engine_version": Bio.__version__,
            "workflow_type": analysis.get("workflow_type", "UNSPECIFIED"),
            "descriptors": analysis["descriptors"],
        },
        "verification": {
            "status": verification.get("status", "NOT_REPORTED"),
            "report_approval": verification.get("report_approval", "HUMAN_REVIEW_REQUIRED"),
            "issues": verification.get("issues", []),
            "scope": "Deterministic output checks only; no semantic scientific validation.",
        },
        "experimental_evidence": {
            "status": "NOT_LINKED",
            "mic_records": [],
            "mcb_records": [],
            "source_authentication": "NOT_PERFORMED",
            "license_review": "NOT_PERFORMED",
            "assay_validation": "NOT_PERFORMED",
        },
        "ai_interpretation": {
            "requested": bool(analysis.get("ai_text")),
            "role": "OPTIONAL_DESCRIPTIVE_TEXT_ONLY",
            "verification_status": (
                verification.get("status", "NOT_REPORTED")
                if analysis.get("ai_text")
                else "NOT_REQUESTED"
            ),
            "changes_computed_values": False,
            "independent_scientific_validation": False,
        },
        "limitations": [
            "This passport records a computational descriptor run, not biological activity.",
            "No antimicrobial activity, toxicity, safety, clinical efficacy, MIC, or MBC is inferred.",
            "No APD6, DBAASP, or CAMP source record is linked or authenticated.",
            "Human scientific review and experimental validation remain necessary.",
        ],
    }
    canonical = json.dumps(
        payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False
    ).encode("utf-8")
    payload["passport_sha256"] = hashlib.sha256(canonical).hexdigest()
    return payload
