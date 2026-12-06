"""Bounded, observable workflow orchestration for one peptide analysis."""
from __future__ import annotations

import math
import time
from datetime import datetime, timezone
from typing import Any

from src.preprocessing.descriptors import calculate_descriptors
from src.preprocessing.sequences import audit_sequence, normalize_sequence_input
from src.verification.descriptor_verifier import verify_descriptor_output

MAX_SEQUENCE_LENGTH = 500
MIN_SEQUENCE_LENGTH = 2


def _event(stage: str, status: str, started: float, detail: str) -> dict[str, Any]:
    return {
        "stage": stage,
        "status": status,
        "duration_ms": round((time.perf_counter() - started) * 1000, 3),
        "detail": detail,
    }


def run_analysis_workflow(raw_input: str) -> dict[str, Any]:
    """Execute normalize -> validate -> calculate -> verify in a fixed, auditable order."""
    events: list[dict[str, Any]] = []

    started = time.perf_counter()
    sequence = normalize_sequence_input(raw_input)
    events.append(_event("Normalize input", "نجاح", started, "تم توحيد حالة الأحرف والمسافات دون دمج سجلات FASTA."))

    started = time.perf_counter()
    audit = audit_sequence(sequence)
    if not audit.is_valid_standard_only:
        reasons = []
        if audit.invalid_characters:
            reasons.append("رموز غير صالحة: " + ", ".join(audit.invalid_characters))
        if audit.ambiguous_characters:
            reasons.append("رموز ملتبسة غير مدعومة: " + ", ".join(audit.ambiguous_characters))
        if not sequence:
            reasons.append("التسلسل فارغ.")
        events.append(_event("Validate sequence", "فشل", started, "؛ ".join(reasons)))
        raise ValueError("؛ ".join(reasons))
    if audit.length < MIN_SEQUENCE_LENGTH or audit.length > MAX_SEQUENCE_LENGTH:
        detail = f"طول التسلسل {audit.length}; النطاق المدعوم {MIN_SEQUENCE_LENGTH}–{MAX_SEQUENCE_LENGTH}."
        events.append(_event("Validate sequence", "فشل", started, detail))
        raise ValueError(detail)
    events.append(_event(
        "Validate sequence",
        "نجاح",
        started,
        f"تسلسل قياسي صالح بطول {audit.length} حمضاً أمينياً.",
    ))

    started = time.perf_counter()
    descriptors = calculate_descriptors(sequence)
    if not all(math.isfinite(value) for value in descriptors.values()):
        events.append(_event("Calculate descriptors", "فشل", started, "ظهرت قيمة غير منتهية."))
        raise ValueError("نتجت قيمة غير منتهية من محرك الواصفات.")
    events.append(_event(
        "Calculate descriptors",
        "نجاح",
        started,
        "حُسبت الواصفات الخمس باستخدام Biopython ProtParam.",
    ))

    started = time.perf_counter()
    verification = verify_descriptor_output(descriptors)
    events.append(_event(
        "Verify computed outputs",
        "نجاح" if verification["status"] == "PASSED" else "مراجعة",
        started,
        "فحص اكتمال الواصفات وصلاحية القيم العددية.",
    ))

    return {
        "sequence": sequence,
        "descriptors": descriptors,
        "created_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "events": events,
        "verification": verification,
        "workflow_type": "BOUNDED_DETERMINISTIC_WORKFLOW",
    }


def verify_ai_stage(analysis: dict[str, Any], ai_text: str) -> dict[str, Any]:
    """Verify AI numeric statements and append an actual verification event."""
    started = time.perf_counter()
    result = verify_descriptor_output(analysis["descriptors"], ai_text)
    analysis["events"].append(_event(
        "Verify AI interpretation",
        "نجاح" if result["status"] == "PASSED" else "مراجعة بشرية",
        started,
        "؛ ".join(result["issues"]) if result["issues"] else "لم يُرصد تعارض في الادعاءات الرقمية المحددة.",
    ))
    analysis["verification"] = result
    analysis["ai_text"] = ai_text
    return result
