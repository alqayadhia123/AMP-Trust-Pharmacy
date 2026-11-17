"""Conservative peptide sequence validation utilities."""
from dataclasses import dataclass

STANDARD_AA = set("ACDEFGHIKLMNPQRSTVWY")
AMBIGUOUS_AA = set("XBZJUO")


@dataclass(frozen=True)
class SequenceAudit:
    normalized_sequence: str
    length: int
    invalid_characters: tuple[str, ...]
    ambiguous_characters: tuple[str, ...]

    @property
    def is_valid_standard_only(self) -> bool:
        return self.length > 0 and not self.invalid_characters and not self.ambiguous_characters


def audit_sequence(sequence: str) -> SequenceAudit:
    """Audit a sequence without silently deleting or rewriting residues."""
    if sequence is None:
        sequence = ""
    normalized = "".join(str(sequence).split()).upper()
    chars = set(normalized)
    invalid = tuple(sorted(chars - STANDARD_AA - AMBIGUOUS_AA))
    ambiguous = tuple(sorted(chars & AMBIGUOUS_AA))
    return SequenceAudit(
        normalized_sequence=normalized,
        length=len(normalized),
        invalid_characters=invalid,
        ambiguous_characters=ambiguous,
    )
