"""Audit the user-supplied E. coli peptide training CSV without training a model."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pandas as pd

REQUIRED_COLUMNS = [
    "SEQUENCE",
    "LENGTH",
    "MIC_μgml",
    "molecular_weight_kDa",
    "MIC_microM",
    "neg_log_mic_microM",
]
AMINO_ACIDS = set("ACDEFGHIKLMNPQRSTVWY")


def audit_dataset(csv_path: str | Path) -> dict:
    path = Path(csv_path)
    raw = path.read_bytes()
    frame = pd.read_csv(path)
    missing = [column for column in REQUIRED_COLUMNS if column not in frame.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    sequences = frame["SEQUENCE"].astype(str).str.upper()
    invalid_chars = sorted(set("".join(sequences)) - AMINO_ACIDS)
    length_mismatch = int((sequences.str.len() != pd.to_numeric(frame["LENGTH"], errors="coerce")).sum())
    mic = pd.to_numeric(frame["MIC_microM"], errors="coerce")
    neglog = pd.to_numeric(frame["neg_log_mic_microM"], errors="coerce")
    formula_error = (neglog - (-__import__("numpy").log10(mic))).abs()

    return {
        "file_name": path.name,
        "sha256": hashlib.sha256(raw).hexdigest(),
        "rows": int(len(frame)),
        "columns": list(frame.columns),
        "duplicate_full_rows": int(frame.duplicated().sum()),
        "duplicate_sequences": int(sequences.duplicated().sum()),
        "invalid_amino_acid_characters": invalid_chars,
        "sequence_length_mismatches": length_mismatch,
        "missing_values_by_column": {k: int(v) for k, v in frame.isna().sum().items()},
        "mic_microM_nonpositive_or_missing": int((mic.isna() | (mic <= 0)).sum()),
        "neg_log10_formula_max_abs_error": float(formula_error.max()),
        "length_min": int(pd.to_numeric(frame["LENGTH"]).min()),
        "length_max": int(pd.to_numeric(frame["LENGTH"]).max()),
        "mic_microM_min": float(mic.min()),
        "mic_microM_median": float(mic.median()),
        "mic_microM_max": float(mic.max()),
        "provenance_status": "user_supplied_file; original publication/source/license/organism/assay metadata not verified",
        "modeling_status": "audit_only; do not train or compare models until provenance and assay compatibility are established",
    }


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", help="Path to ecolitraining_set_80.csv")
    parser.add_argument("--output", default="ecoli_training_audit.json")
    args = parser.parse_args()
    report = audit_dataset(args.csv_path)
    Path(args.output).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
