from src.preprocessing.sequences import audit_sequence


def test_standard_sequence_is_valid():
    result = audit_sequence("ACDEFG")
    assert result.is_valid_standard_only
    assert result.length == 6


def test_whitespace_and_case_normalized():
    result = audit_sequence(" acd\nEF ")
    assert result.normalized_sequence == "ACDEF"


def test_ambiguous_residue_is_flagged_not_deleted():
    result = audit_sequence("ACX")
    assert result.normalized_sequence == "ACX"
    assert result.ambiguous_characters == ("X",)
    assert not result.is_valid_standard_only


def test_invalid_character_is_reported():
    result = audit_sequence("ACD*")
    assert result.invalid_characters == ("*",)
