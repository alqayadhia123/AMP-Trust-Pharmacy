"""Tabular source auditing with conservative MIC parsing and provenance fields."""
from __future__ import annotations

import csv
import hashlib
from pathlib import Path
from typing import Any

from .mic import parse_mic_value


MIC_NAME_HINTS = ("mic", "minimum_inhibitory", "inhibitory_concentration")
MIC_TRANSFORM_EXCLUSIONS = ("neg_log", "negative_log", "log_mic", "logmic", "p_mic", "pmic")


def _is_raw_mic_column(normalized_name: str) -> bool:
    """Avoid treating transformed outcomes (e.g. -log10 MIC) as raw MIC."""
    compact = normalized_name.replace("_", "")
    return (
        any(hint in normalized_name for hint in MIC_NAME_HINTS)
        and not any(token in normalized_name or token in compact for token in MIC_TRANSFORM_EXCLUSIONS)
    )


def sha256_file(path: str | Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def inventory_files(root: str | Path) -> list[dict[str, Any]]:
    """Inventory files recursively; never modifies input files."""
    root = Path(root)
    rows = []
    if not root.exists():
        return rows
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        rows.append({
            "path": str(path),
            "name": path.name,
            "suffix": path.suffix.lower(),
            "size_bytes": path.stat().st_size,
            "sha256": sha256_file(path),
            "source_group": path.relative_to(root).parts[0] if path != root and len(path.relative_to(root).parts) > 1 else path.parent.name,
        })
    return rows


def _read_delimited(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        sample = handle.read(8192)
        handle.seek(0)
        try:
            dialect = csv.Sniffer().sniff(sample, delimiters=",;\t|")
        except csv.Error:
            dialect = csv.excel
        reader = csv.DictReader(handle, dialect=dialect)
        headers = list(reader.fieldnames or [])
        rows = [dict(row) for row in reader]
    return headers, rows


def audit_delimited_file(path: str | Path) -> dict[str, Any]:
    """Return schema, duplicate and MIC audit records for a CSV/TSV-like file.

    MIC qualifiers and raw strings are preserved. No missing value is labelled
    inactive or safe. This utility intentionally does not harmonize units.
    """
    path = Path(path)
    headers, rows = _read_delimited(path)
    normalized_headers = {h: h.strip().lower().replace(" ", "_") for h in headers}
    mic_columns = [
        original for original, normalized in normalized_headers.items()
        if _is_raw_mic_column(normalized)
    ]
    sequence_columns = [
        original for original, normalized in normalized_headers.items()
        if normalized in {"sequence", "peptide_sequence", "aa_sequence", "amino_acid_sequence"}
    ]

    invalid_measurements = []
    for row_index, row in enumerate(rows, start=2):
        for column in mic_columns:
            raw = row.get(column)
            if raw is None or not str(raw).strip():
                continue
            parsed = parse_mic_value(raw)
            if parsed.numeric_value is None:
                invalid_measurements.append({
                    "row_number": row_index, "column": column,
                    "raw_value": str(raw), "reason": "unparseable_or_nonpositive",
                })

    duplicate_groups: dict[str, list[int]] = {}
    for row_index, row in enumerate(rows, start=2):
        for column in sequence_columns:
            sequence = "".join((row.get(column) or "").split()).upper()
            if sequence:
                duplicate_groups.setdefault(sequence, []).append(row_index)

    duplicates = [
        {"sequence": seq, "row_numbers": indices, "count": len(indices)}
        for seq, indices in duplicate_groups.items() if len(indices) > 1
    ]

    return {
        "file": str(path),
        "row_count": len(rows),
        "headers": headers,
        "column_types": {
            header: sorted({type(row.get(header)).__name__ for row in rows})
            for header in headers
        },
        "mic_columns_detected": mic_columns,
        "sequence_columns_detected": sequence_columns,
        "invalid_measurements": invalid_measurements,
        "duplicate_sequences": duplicates,
        "missing_values": {
            header: sum(row.get(header) is None or not str(row.get(header)).strip() for row in rows)
            for header in headers
        },
        "sha256": sha256_file(path),
    }
