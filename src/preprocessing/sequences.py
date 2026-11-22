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

def normalize_sequence_input(raw: str | None) -> str:
    """Normalize plain sequence text or exactly one FASTA record.

    Multi-record FASTA and malformed FASTA are rejected rather than silently
    concatenated, because doing so would create a sequence that was not supplied
    as a single peptide.
    """
    text = "" if raw is None else str(raw)
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        return ""

    has_fasta_header = any(line.startswith(">") for line in lines)
    if not has_fasta_header:
        return "".join("".join(lines).split()).upper()

    records: list[str] = []
    current: list[str] | None = None
    for line in lines:
        if line.startswith(">"):
            if current is not None:
                records.append("".join(current))
            if not line[1:].strip():
                raise ValueError("عنوان FASTA فارغ؛ أدخل عنواناً للسجل.")
            current = []
        else:
            if current is None:
                raise ValueError("صيغة FASTA غير صحيحة: يوجد تسلسل قبل سطر العنوان (>).")
            current.append(line)

    if current is not None:
        records.append("".join(current))

    if len(records) != 1:
        raise ValueError(
            "يحتوي ملف FASTA على أكثر من سجل. أدخل سجلاً واحداً فقط؛ "
            "لن يتم دمج تسلسلات ببتيدات مختلفة."
        )
    if not records[0].strip():
        raise ValueError("سجل FASTA فارغ؛ أدخل تسلسلاً بعد سطر العنوان.")

    return "".join(records[0].split()).upper()

