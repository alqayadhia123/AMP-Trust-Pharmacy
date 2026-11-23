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
    r"\b(?:MIC|MBC)\b\s*(?:(?:value|of|is)\s*)?[:=]?\s*[<>≤≥]?\s*\d",
    re.IGNORECASE,
)


def _number_of_decimals(token: str) -> int:
    separator = "." if "." in token else "," if "," in token else None
    return len(token.split(separator, 1)[1]) if separator else 0


def verify_descriptor_output(
    descriptors: dict[str, float],
    ai_text: str | None = None,
) -> dict[str, Any]:
    """Check computed outputs and, when present, named numeric claims in AI text.

    This is a narrow numeric consistency check, not semantic fact verification.
    """
    expected_keys = set(DESCRIPTOR_ALIASES)
    missing = sorted(expected_keys - set(descriptors))
    invalid = sorted(
        key for key, value in descriptors.items()
        if not isinstance(value, (int, float)) or not math.isfinite(value)
    )
    issues: list[str] = []
    checks = {
        "descriptor_keys_complete": not missing,
        "descriptor_values_finite": not invalid,
        "ai_numeric_claims_consistent": True,
        "no_unverified_mic_mbc_values": True,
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
        for descriptor, alias in DESCRIPTOR_ALIASES.items():
            if descriptor not in descriptors or not isinstance(descriptors[descriptor], (int, float)):
                continue
            pattern = re.compile(
                alias + r"[\s:=：]{0,24}" + NUMBER,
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
