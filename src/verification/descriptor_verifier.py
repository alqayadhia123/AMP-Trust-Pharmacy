"""Deterministic verification for AI text against computed peptide descriptors."""
from __future__ import annotations

import math
import re
from typing import Any

DESCRIPTOR_ALIASES = {
    "Molecular weight (Da)": r"(?:molecular\s+weight|الوزن\s+الجزيئي)",
    "Theoretical pI": r"(?:theoretical\s*pI|(?:^|\W)pI(?:$|\W)|النقطة\s+الأيزوكهربائية)",
    "Aromaticity": r"(?:aromaticity|الأروماتية)",
    "Instability index": r"(?:instability\s+index|مؤشر\s+عدم\s+الاستقرار)",
    "GRAVY": r"\bGRAVY\b",
}
NUMBER = r"([-+]?\d+(?:[.,]\d+)?)"
MIC_MBC_NUMBER = re.compile(
    r"\b(?:MIC|MBC)\b(?:\s+(?:value|of|is))*\s*[:=]?\s*[<>≤≥]?\s*\d",
    re.IGNORECASE,
)
UNSUPPORTED_BIOLOGICAL_CLAIM = re.compile(
    r"\b(?:is|are)\s+(?:antimicrobial|antibacterial|toxic|non-toxic|safe|effective)\b"
    r"|\b(?:active|effective)\s+against\b"
    r"|(?:فعال|فعّال)\s+ضد"
    r"|(?:يثبت|يؤكد|يُظهر)\s+(?:الفعالية|النشاط\s+المضاد|السلامة|الأمان|السمية)",
    re.IGNORECASE,
)
NEGATION_BEFORE_CLAIM = re.compile(
    r"\b(?:not|no|cannot|without|does not|isn't)\b|لا\s+|ليس\s+|غير\s+|لا\s+يمكن|لا\s+يثبت|لا\s+توجد",
    re.IGNORECASE,
)
SENTENCE_BOUNDARIES = ".!?؟;\n"


def _claim_is_negated(text: str, claim_start: int) -> bool:
    """Limit negation screening to the current sentence/clause."""
    start = max(text.rfind(boundary, 0, claim_start) for boundary in SENTENCE_BOUNDARIES) + 1
    return bool(NEGATION_BEFORE_CLAIM.search(text[start:claim_start]))


def _number_of_decimals(token: str) -> int:
    separator = "." if "." in token else "," if "," in token else None
    return len(token.split(separator, 1)[1]) if separator else 0


def verify_descriptor_output(
    descriptors: dict[str, float],
    ai_text: str | None = None,
) -> dict[str, Any]:
    """Check output integrity and a narrow set of explicit AI claims.

    This is deterministic phrase/numeric screening, not comprehensive semantic
    verification or evidence validation.
    """
    expected_keys = set(DESCRIPTOR_ALIASES)
    missing = sorted(expected_keys - set(descriptors))
    invalid = sorted(
        key for key, value in descriptors.items()
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value)
    )
    issues: list[str] = []
    checks = {
        "descriptor_keys_complete": not missing,
        "descriptor_values_finite": not invalid,
        "ai_numeric_claims_consistent": True,
        "no_unverified_mic_mbc_values": True,
        "no_flagged_positive_biological_claims": True,
    }
    if missing:
        issues.append("واصفات مفقودة: " + ", ".join(missing))
    if invalid:
        issues.append("قيم غير رقمية أو غير منتهية: " + ", ".join(invalid))

    checked_claims: list[dict[str, Any]] = []
    if ai_text:
        if MIC_MBC_NUMBER.search(ai_text):
            checks["no_unverified_mic_mbc_values"] = False
            issues.append("يتضمن تفسير الذكاء الاصطناعي قيمة MIC/MBC رقمية دون سجل أدلة موثق مرتبط.")

        for claim in UNSUPPORTED_BIOLOGICAL_CLAIM.finditer(ai_text):
            if not _claim_is_negated(ai_text, claim.start()):
                checks["no_flagged_positive_biological_claims"] = False
                issues.append(
                    "رُصدت صياغة تقريرية عن النشاط أو الفعالية أو السمية أو السلامة؛ "
                    "يلزم ربطها بدليل تجريبي ومراجعة بشرية."
                )
                break

        for descriptor, alias in DESCRIPTOR_ALIASES.items():
            if descriptor not in descriptors or isinstance(descriptors[descriptor], bool) or not isinstance(descriptors[descriptor], (int, float)):
                continue
            pattern = re.compile(
                alias + r"(?:\s+(?:value|is|of|equals)\s*)?[\s:=：]{0,24}" + NUMBER,
                re.IGNORECASE,
            )
            for match in pattern.finditer(ai_text):
                token = match.group(1)
                try:
                    stated = float(token.replace(",", "."))
                except ValueError:
                    continue
                expected = float(descriptors[descriptor])
                tolerance = 0.5 * (10 ** -_number_of_decimals(token)) + 1e-9
                passed = math.isfinite(stated) and abs(stated - expected) <= tolerance
                checked_claims.append({
                    "descriptor": descriptor,
                    "stated_value": stated,
                    "computed_value": expected,
                    "tolerance": tolerance,
                    "passed": passed,
                })
                if not passed:
                    checks["ai_numeric_claims_consistent"] = False
                    issues.append(
                        f"تعارض رقمي في {descriptor}: النص ذكر {stated:g} "
                        f"بينما القيمة المحسوبة {expected:.8g}."
                    )

    passed = all(checks.values())
    return {
        "status": "PASSED" if passed else "REVIEW_REQUIRED",
        "checks": checks,
        "issues": issues,
        "checked_claims": checked_claims,
        "semantic_verification": "NOT_IMPLEMENTED",
        "report_approval": "READY" if passed else "BLOCKED_PENDING_HUMAN_REVIEW",
    }
