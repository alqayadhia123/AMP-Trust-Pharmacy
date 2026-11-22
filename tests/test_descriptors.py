import math

from src.preprocessing.descriptors import calculate_descriptors


def test_calculate_descriptors_returns_expected_finite_metrics():
    result = calculate_descriptors("ACDEFGHIK")

    assert set(result) == {
        "Molecular weight (Da)",
        "Theoretical pI",
        "Aromaticity",
        "Instability index",
        "GRAVY",
    }
    assert all(math.isfinite(value) for value in result.values())
    assert result["Molecular weight (Da)"] > 0
    assert 0 <= result["Aromaticity"] <= 1
