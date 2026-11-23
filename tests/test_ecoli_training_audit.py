import pandas as pd
import pytest

from src.preprocessing.ecoli_training_audit import audit_dataset


def test_audit_dataset_reports_schema_and_sequence_checks(tmp_path):
    path = tmp_path / "sample.csv"
    pd.DataFrame({
        "SEQUENCE": ["ACDE", "KLV"],
        "LENGTH": [4, 3],
        "MIC_μgml": [1.0, 2.0],
        "molecular_weight_kDa": [0.4, 0.3],
        "MIC_microM": [2.5, 6.0],
        "neg_log_mic_microM": [-0.3979400087, -0.7781512504],
    }).to_csv(path, index=False)

    result = audit_dataset(path)
    assert result["rows"] == 2
    assert result["duplicate_sequences"] == 0
    assert result["sequence_length_mismatches"] == 0
    assert result["invalid_amino_acid_characters"] == []
    assert result["provenance_status"].startswith("user_supplied_file")


def test_audit_dataset_rejects_missing_columns(tmp_path):
    path = tmp_path / "bad.csv"
    pd.DataFrame({"SEQUENCE": ["ACD"]}).to_csv(path, index=False)
    with pytest.raises(ValueError, match="Missing required columns"):
        audit_dataset(path)
