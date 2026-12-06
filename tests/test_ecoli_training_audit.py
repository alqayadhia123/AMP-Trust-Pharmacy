import math
import pandas as pd
import pytest
from Bio.SeqUtils.ProtParam import ProteinAnalysis

from src.preprocessing.ecoli_training_audit import audit_dataset


def test_audit_dataset_reports_sequence_and_measurement_consistency(tmp_path):
    sequence_a, sequence_b = "ACDE", "KLV"
    mw_a = ProteinAnalysis(sequence_a).molecular_weight() / 1000
    mw_b = ProteinAnalysis(sequence_b).molecular_weight() / 1000
    mic_mass_a, mic_mass_b = 1.0, 2.0
    mic_um_a, mic_um_b = mic_mass_a / mw_a, mic_mass_b / mw_b
    path = tmp_path / "sample.csv"
    pd.DataFrame({
        "SEQUENCE": [sequence_a, sequence_b],
        "LENGTH": [4, 3],
        "MIC_μgml": [mic_mass_a, mic_mass_b],
        "molecular_weight_kDa": [mw_a, mw_b],
        "MIC_microM": [mic_um_a, mic_um_b],
        "neg_log_mic_microM": [-math.log10(mic_um_a), -math.log10(mic_um_b)],
    }).to_csv(path, index=False)

    result = audit_dataset(path)
    assert result["rows"] == 2
    assert result["duplicate_sequences"] == 0
    assert result["sequence_length_mismatches"] == 0
    assert result["invalid_amino_acid_characters"] == []
    assert result["mic_mass_to_molar_rows_over_0_001_microM_error"] == 0
    assert result["molecular_weight_rows_over_0_001_kDa_error"] == 0
    assert result["provenance_status"].startswith("user_supplied_file")


def test_audit_dataset_rejects_missing_columns(tmp_path):
    path = tmp_path / "bad.csv"
    pd.DataFrame({"SEQUENCE": ["ACD"]}).to_csv(path, index=False)
    with pytest.raises(ValueError, match="Missing required columns"):
        audit_dataset(path)
