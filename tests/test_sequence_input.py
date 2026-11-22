import pytest

from src.preprocessing.sequences import normalize_sequence_input


def test_plain_sequence_normalizes_case_and_whitespace():
    assert normalize_sequence_input(" acd\nEF ") == "ACDEF"


def test_single_fasta_record_is_normalized():
    raw = ">peptide_1 description\nACD EF\nGH"
    assert normalize_sequence_input(raw) == "ACDEFGH"


def test_multiple_fasta_records_are_rejected_not_concatenated():
    raw = ">peptide_A\nACDEFG\n>peptide_B\nKLMNPQ"
    with pytest.raises(ValueError, match="أكثر من سجل"):
        normalize_sequence_input(raw)


def test_sequence_before_fasta_header_is_rejected():
    with pytest.raises(ValueError, match="قبل سطر العنوان"):
        normalize_sequence_input("ACDEFG\n>peptide_A\nKLMNPQ")


def test_empty_fasta_header_is_rejected():
    with pytest.raises(ValueError, match="عنوان FASTA فارغ"):
        normalize_sequence_input(">\nACDEFG")


def test_empty_fasta_record_is_rejected():
    with pytest.raises(ValueError, match="سجل FASTA فارغ"):
        normalize_sequence_input(">peptide_A\n")
