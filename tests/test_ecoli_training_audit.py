import pandas as pd
import pytest
from Bio.SeqUtils.ProtParam import ProteinAnalysis

from src.preprocessing.ecoli_training_audit import audit_dataset


def test_audit_dataset_reports_sequence_and_measurement_consistency(tmp_path):
    sequence = "ACDE"
    mw = ProteinAnalysis(sequence).molecular_weight() / 1000
    mic_mass = 1.0
    mic_um = mic_mass / mw
    path = tmp_path / "sample.csv"
    pd.DataFrame({
        "SEQUENCE": [sequence, "KLV"],
        "LENGTH": [4, 3],
        "MIC_μgml": [mic_mass, 2.0],
        "molecular_weight_kDa": [mw, ProteinAnalysis("KLV").molecular_weight()/1000],
        "MIC_microM": [mic_um, 6.0],
        "neg_log_mic_microM": [-__import__("math").log10(mic_um), -0.7781512504],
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
