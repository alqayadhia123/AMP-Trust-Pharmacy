from pathlib import Path

from src.preprocessing.tabular import audit_delimited_file, inventory_files


def test_inventory_hashes_file(tmp_path: Path):
    source = tmp_path / "dbaasp" / "sample.csv"
    source.parent.mkdir()
    source.write_text("id,sequence\n1,ACD\n", encoding="utf-8")
    rows = inventory_files(tmp_path)
    assert len(rows) == 1
    assert len(rows[0]["sha256"]) == 64
    assert rows[0]["source_group"] == "dbaasp"


def test_tabular_audit_preserves_mic_qualifier_and_flags_bad_value(tmp_path: Path):
    source = tmp_path / "measurements.csv"
    source.write_text(
        "peptide_id,sequence,MIC (ug/mL),organism\n"
        "p1,ACD,>32,E. coli\n"
        "p2,ACD,unknown,E. coli\n"
        "p3,EFG,,S. aureus\n",
        encoding="utf-8",
    )
    result = audit_delimited_file(source)
    assert result["row_count"] == 3
    assert result["mic_columns_detected"] == ["MIC (ug/mL)"]
    assert result["duplicate_sequences"][0]["count"] == 2
    assert result["invalid_measurements"][0]["raw_value"] == "unknown"


def test_tabular_audit_excludes_log_transformed_mic_from_raw_measurements(tmp_path: Path):
    source = tmp_path / "transformed.csv"
    source.write_text(
        "SEQUENCE,MIC_μgml,MIC_microM,neg_log_mic_microM\\n"
        "ACD,1.0,2.0,-0.30103\\n"
        "EFG,2.0,4.0,-0.60206\\n",
        encoding="utf-8",
    )
    result = audit_delimited_file(source)
    assert result["mic_columns_detected"] == ["MIC_μgml", "MIC_microM"]
    assert result["invalid_measurements"] == []
