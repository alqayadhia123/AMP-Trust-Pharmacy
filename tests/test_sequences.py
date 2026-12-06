"""Regression tests for peptide sequence auditing and descriptors.

The supplied benchmark values are intentionally not asserted here: they must be
recomputed and reviewed against the project's installed Biopython version first.
"""
import math

import pytest

from src.preprocessing.descriptors import calculate_descriptors
from src.preprocessing.sequences import audit_sequence, normalize_sequence_input


VALID_BENCHMARK_SEQUENCES = [
    ("GIGKFLHSAKKFGKAFVGEIMNS", 23),
    ("KWKLFKKIGAVLKVL", 15),
    ("RWKLFKKIRRVKFL", 14),
    ("DAEFRHDSGYEVHHQK", 16),
    ("SSSSNNNNQQQQTTTTDDDD", 20),
    ("LLLLIIIIVVVVFFFFAAAA", 20),
    ("FWYFWYFWYFWY", 12),
]


@pytest.mark.parametrize(("sequence", "expected_length"), VALID_BENCHMARK_SEQUENCES)
def test_benchmark_standard_sequences_pass_audit(sequence, expected_length):
    result = audit_sequence(sequence)

    assert result.normalized_sequence == sequence
    assert result.length == expected_length
    assert result.is_valid_standard_only
    assert result.invalid_characters == ()
    assert result.ambiguous_characters == ()


@pytest.mark.parametrize("sequence", [item[0] for item in VALID_BENCHMARK_SEQUENCES])
def test_benchmark_sequences_produce_finite_descriptors(sequence):
    descriptors = calculate_descriptors(sequence)

    expected_keys = {
        "Molecular weight (Da)",
        "Theoretical pI",
        "Aromaticity",
        "Instability index",
        "GRAVY",
    }
    assert set(descriptors) == expected_keys
    assert all(math.isfinite(value) for value in descriptors.values())
    assert descriptors["Molecular weight (Da)"] > 0
    assert 0 <= descriptors["Theoretical pI"] <= 14
    assert 0 <= descriptors["Aromaticity"] <= 1


def test_lowercase_benchmark_sequence_is_normalized():
    raw = "gigkflhsakkfgkafvgeimns"

    normalized = normalize_sequence_input(raw)
    result = audit_sequence(raw)

    assert normalized == "GIGKFLHSAKKFGKAFVGEIMNS"
    assert result.normalized_sequence == normalized
    assert result.is_valid_standard_only


def test_ambiguous_residues_are_flagged_not_silently_removed():
    result = audit_sequence("KWKLFKKXJGAVLKVL")

    assert result.normalized_sequence == "KWKLFKKXJGAVLKVL"
    assert set(result.ambiguous_characters) == {"X", "J"}
    assert result.invalid_characters == ()
    assert not result.is_valid_standard_only


def test_short_standard_sequence_passes_alphabet_audit_only():
    # audit_sequence currently checks alphabet/ambiguity, not minimum peptide length.
    result = audit_sequence("KWK")

    assert result.length == 3
    assert result.is_valid_standard_only


def test_digits_and_symbols_are_reported_as_invalid_characters():
    result = audit_sequence("KWKLFKK123@VL")

    assert set(result.invalid_characters) == {"1", "2", "3", "@"}
    assert not result.is_valid_standard_only


def test_normalizer_uppercases_and_preserves_sequence_content():
    assert normalize_sequence_input(" gigkflk\n") == "GIGKFLK"
