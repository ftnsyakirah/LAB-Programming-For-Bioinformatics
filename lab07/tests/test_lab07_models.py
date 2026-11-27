import pytest

from src.models import DNASequence, BiologicalSample, SampleCollection

def test_invalid_dna_raises():
    with pytest.raises(ValueError):
        DNASequence("ISO_004", "123")

def test_name_is_read_only():
    dna = DNASequence("gene1", "ATGC")

    with pytest.raises(AttributeError):
        dna.name = "new_name"     

def test_results_returns_copy():
    dna = DNASequence("gene1", "ATGC")
    sample = BiologicalSample("S1", "Control", dna)

    sample.add_result("score", 95)

    results_copy = sample.results
    results_copy["score"] = 100

    assert sample.results["score"] == 95 