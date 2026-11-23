"""Conservative, in-memory audit of user-supplied peptide evidence tables.

This module checks file structure and measurement context. It does not
authenticate sources, validate licenses, harmonize units, or establish
biological activity or safety.
"""
from __future__ import annotations

import csv
import hashlib
import io
import re
from pathlib import Path
from typing import Any

from src.preprocessing.mic import parse_mic_value
from src.preprocessing.sequences import audit_sequence

MAX_UPLOAD_BYTES = 10 * 1024 * 1024

FIELD_ALIASES = {
    "sequence": ("sequence", "peptide_sequence", "aa_sequence", "amino_acid_sequence"),
    "mic": (
        "mic", "mic_value", "mic_ug_ml", "mic_g_ml", "mic_mg_l",
        "minimum_inhibitory_concentration",
    ),
    "unit": ("mic_unit", "mic_units", "unit", "concentration_unit"),
    "organism": ("organism", "species", "target_organism", "microorganism"),
    "assay_method": ("assay_method", "method", "test_method"),
    "source_reference": (
        "source_reference", "source_record_id", "source_id", "source_citation", "accession",
        "citation", "reference", "doi", "source", "source_name", "database",
    ),
    "strain": ("strain", "organism_strain", "target_strain"),
}
REQUIRED_CONTEXT = ("sequence", "mic", "unit", "organism", "assay_method", "source_reference")


def _normalize_header(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", value.strip().lower()).strip("_")


def audit_uploaded_evidence(filename: str, content: bytes) -> dict[str, Any]:
    """Audit a user-provided CSV/TSV byte payload without writing it to disk."""
    suffix = Path(filename).suffix.lower()
    if suffix not in {".csv", ".tsv"}:
        raise ValueError("صيغة الملف غير مدعومة؛ ارفع ملف CSV أو TSV فقط.")
    if not content:
        raise ValueError("الملف فارغ.")
    if len(content) > MAX_UPLOAD_BYTES:
        raise ValueError("حجم الملف يتجاوز الحد المسموح به وهو 10 MiB.")

    try:
        text = content.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ValueError("تعذر قراءة الملف بترميز UTF-8؛ احفظه بصيغة UTF-8 ثم أعد المحاولة.") from exc

    sample = text[:8192]
    try:
        dialect = csv.Sniffer().sniff(sample, delimiters=",;\t|")
    except csv.Error:
        dialect = csv.excel_tab if suffix == ".tsv" else csv.excel

    reader = csv.DictReader(io.StringIO(text, newline=""), dialect=dialect)
    headers = list(reader.fieldnames or [])
    if not headers or not any(header and header.strip() for header in headers):
        raise ValueError("لم يتم العثور على صف عناوين صالح في الملف.")

    normalized_to_original: dict[str, str] = {}
    for header in headers:
        if header and _normalize_header(header):
            normalized_to_original.setdefault(_normalize_header(header), header)

    column_map: dict[str, str | None] = {}
    for field, aliases in FIELD_ALIASES.items():
        column_map[field] = next(
            (normalized_to_original[alias] for alias in aliases if alias in normalized_to_original),
            None,
        )

    rows = list(reader)
    if not rows:
        raise ValueError("الملف يحتوي على عناوين فقط ولا يحتوي على سجلات بيانات.")

    digest = hashlib.sha256(content).hexdigest()
    preview: list[dict[str, Any]] = []
    duplicate_rows: dict[str, list[int]] = {}
    incomplete_count = 0
    invalid_mic_count = 0
    invalid_sequence_count = 0
    complete_context_count = 0

    for row_number, row in enumerate(rows, start=2):
        values = {
            field: (str(row.get(column) or "").strip() if column else "")
            for field, column in column_map.items()
        }
        missing = [
            field for field in REQUIRED_CONTEXT
            if not values.get(field)
        ]

        sequence_audit = audit_sequence(values["sequence"])
        if values["sequence"]:
            duplicate_rows.setdefault(sequence_audit.normalized_sequence, []).append(row_number)
        sequence_valid = sequence_audit.is_valid_standard_only

        mic = parse_mic_value(values["mic"])
        mic_valid = mic.numeric_value is not None
        if values["mic"] and not mic_valid:
            invalid_mic_count += 1
        if values["sequence"] and not sequence_valid:
            invalid_sequence_count += 1

        if missing or not sequence_valid or not mic_valid:
            incomplete_count += 1
        else:
            complete_context_count += 1

        preview.append({
            "row_number": row_number,
            "sequence_length": sequence_audit.length,
            "sequence_status": "VALID_STANDARD" if sequence_valid else "INVALID_OR_MISSING",
            "mic_raw": mic.raw_value,
            "mic_operator": mic.operator,
            "mic_numeric_component": mic.numeric_value,
            "missing_context_fields": ", ".join(missing),
            "row_status": (
                "NEEDS_REVIEW"
                if missing or not sequence_valid or not mic_valid
                else "CONTEXT_COMPLETE_NOT_SCIENTIFICALLY_VALIDATED"
            ),
        })

    duplicates = [
        {"row_numbers": positions, "count": len(positions)}
        for positions in duplicate_rows.values()
        if len(positions) > 1
    ]

    return {
        "filename": Path(filename).name,
        "file_size_bytes": len(content),
        "sha256": digest,
        "row_count": len(rows),
        "headers": headers,
        "column_mapping": column_map,
        "required_context_fields": list(REQUIRED_CONTEXT),
        "rows_with_complete_context_and_parseable_values": complete_context_count,
        "rows_needing_review": incomplete_count,
        "invalid_mic_values": invalid_mic_count,
        "invalid_or_ambiguous_sequences": invalid_sequence_count,
        "duplicate_sequence_groups": len(duplicates),
        "duplicate_rows": duplicates,
        "preview_rows": preview[:20],
        "audit_status": (
            "STRUCTURE_AND_CONTEXT_COMPLETE_HUMAN_REVIEW_REQUIRED"
            if incomplete_count == 0
            else "INCOMPLETE_CONTEXT_OR_INVALID_ROWS_HUMAN_REVIEW_REQUIRED"
        ),
        "scientific_validation": "NOT_PERFORMED",
        "source_authentication": "NOT_PERFORMED",
        "license_review": "NOT_PERFORMED",
        "unit_harmonization": "NOT_PERFORMED",
        "persistence": "IN_MEMORY_ONLY_NO_FILE_WRITTEN_BY_THIS_AUDIT",
    }
