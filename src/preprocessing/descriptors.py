"""Physicochemical peptide descriptors computed with Biopython."""

from Bio.SeqUtils.ProtParam import ProteinAnalysis


def calculate_descriptors(sequence: str) -> dict[str, float]:
    """Calculate descriptive physicochemical properties for a validated sequence."""
    analysis = ProteinAnalysis(sequence)
    return {
        "Molecular weight (Da)": analysis.molecular_weight(),
        "Theoretical pI": analysis.isoelectric_point(),
        "Aromaticity": analysis.aromaticity(),
        "Instability index": analysis.instability_index(),
        "GRAVY": analysis.gravy(),
    }
