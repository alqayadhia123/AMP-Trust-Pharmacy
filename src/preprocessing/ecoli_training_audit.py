"""Audit the user-supplied E. coli peptide CSV; never infer biological validity."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from Bio.SeqUtils.ProtParam import ProteinAnalysis

REQUIRED_COLUMNS = [
    "SEQUENCE", "LENGTH", "MIC_μgml",
    "molecular_weight_kDa", "MIC_microM", "neg_log_mic_microM",
]
AMINO_ACIDS = set("ACDEFGHIKLMNPQRSTVWY")


def audit_dataset(csv_path: str | Path) -> dict:
    path = Path(csv_path)
    raw = path.read_bytes()
    frame = pd.read_csv(path)
    missing = [column for column in REQUIRED_COLUMNS if column not in frame.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    if frame.empty:
        raise ValueError("Dataset contains no records")

    sequences = frame["SEQUENCE"].fillna("").astype(str).str.replace(r"\\s+", "", regex=True).str.upper()
    invalid_by_row = sequences.map(lambda seq: sorted(set(seq) - AMINO_ACIDS))
    invalid_chars = sorted(set(char for chars in invalid_by_row for char in chars))
    length = pd.to_numeric(frame["LENGTH"], errors="coerce")
    length_mismatch = int((sequences.str.len() != length).sum())

    mic_um = pd.to_numeric(frame["MIC_microM"], errors="coerce")
    mic_mass = pd.to_numeric(frame["MIC_μgml"], errors="coerce")
    mw_kda = pd.to_numeric(frame["molecular_weight_kDa"], errors="coerce")
    neglog = pd.to_numeric(frame["neg_log_mic_microM"], errors="coerce")
    positive_mic = mic_um.notna() & (mic_um > 0)
    formula_error = (neglog[positive_mic] + np.log10(mic_um[positive_mic])).abs()

    # Since μg/mL == mg/L and kDa == 1000 g/mol:
    # MIC(μM) = MIC(μg/mL) / MW(kDa). This is an internal consistency check,
    # not evidence that the original assay or units were reported correctly.
    valid_conversion = mic_mass.notna() & mw_kda.notna() & (mw_kda > 0) & mic_um.notna()
    conversion_error = (mic_um[valid_conversion] - mic_mass[valid_conversion] / mw_kda[valid_conversion]).abs()

    valid_sequences = sequences.map(lambda seq: bool(seq) and not (set(seq) - AMINO_ACIDS))
    calculated_mw = pd.Series(np.nan, index=frame.index, dtype=float)
    for index in frame.index[valid_sequences]:
        calculated_mw.loc[index] = ProteinAnalysis(sequences.loc[index]).molecular_weight() / 1000.0
    comparable_mw = calculated_mw.notna() & mw_kda.notna()
    mw_error = (calculated_mw[comparable_mw] - mw_kda[comparable_mw]).abs()

    numeric_columns = [length, mic_um, mic_mass, mw_kda, neglog]
    missing_numeric = int(sum(series.isna().sum() for series in numeric_columns))
    return {
        "file_name": path.name,
        "sha256": hashlib.sha256(raw).hexdigest(),
        "rows": int(len(frame)),
        "columns": list(frame.columns),
        "duplicate_full_rows": int(frame.duplicated().sum()),
        "duplicate_sequences": int(sequences.duplicated().sum()),
        "invalid_amino_acid_characters": invalid_chars,
        "invalid_sequence_rows": int((~valid_sequences).sum()),
        "sequence_length_mismatches": length_mismatch,
        "missing_values_by_column": {k: int(v) for k, v in frame.isna().sum().items()},
        "numeric_parse_missing_count_across_required_numeric_fields": missing_numeric,
        "mic_microM_nonpositive_or_missing": int((mic_um.isna() | (mic_um <= 0)).sum()),
        "neg_log10_formula_max_abs_error": float(formula_error.max()) if len(formula_error) else None,
        "mic_mass_to_molar_conversion_max_abs_error_microM": float(conversion_error.max()) if len(conversion_error) else None,
        "mic_mass_to_molar_rows_over_0_001_microM_error": int((conversion_error > 0.001).sum()),
        "molecular_weight_max_abs_error_kDa_vs_biopython": float(mw_error.max()) if len(mw_error) else None,
        "molecular_weight_rows_over_0_001_kDa_error": int((mw_error > 0.001).sum()),
        "length_min": int(length.min()),
        "length_max": int(length.max()),
        "mic_microM_min": float(mic_um.min()),
        "mic_microM_median": float(mic_um.median()),
        "mic_microM_max": float(mic_um.max()),
        "organism_and_strain": "not present in the supplied six-column file; E. coli designation is inferred from the filename only",
        "assay_metadata": "not present in the supplied file",
        "provenance_status": "user_supplied_file; original publication/source/license/organism/assay metadata not verified",
        "compatibility_status": "schema-compatible with project sequence and MIC audit concepts; biological cross-source comparability is NOT established",
        "modeling_status": "audit_only; do not train or compare models until provenance, target definition, organism/strain and assay compatibility are established",
    }


def main() -> None:
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", help="Path to ecolitraining_set_80.csv")
    parser.add_argument("--output", default="ecoli_training_audit.json")
    args = parser.parse_args()
    report = audit_dataset(args.csv_path)
    Path(args.output).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
