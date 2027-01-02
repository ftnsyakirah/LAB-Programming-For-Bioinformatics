import pytest

from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction

from src.bio_tools import translate_record, gc_table
from Bio.SeqRecord import SeqRecord


def test_translate_agreement():
    """Compare our translation with Biopython."""
    record = SeqRecord(Seq("ATGGCTTAA"), id="test")
    result = translate_record(record, to_stop=False)
    expected = str(record.seq.translate(to_stop=False))
    assert result == expected


def test_gc_agreement():
    """Compare our GC percentage with Biopython."""
    record = SeqRecord(Seq("ATGCGC"), id="test")
    result = gc_table([record])[0]["gc_percent"]
    expected = round(gc_fraction(record.seq) * 100, 2)
    assert result == expected


def test_translate_partial_codon():
    """Check that incomplete codons are ignored."""
    record = SeqRecord(Seq("ATGGCTA"), id="test")
    result = translate_record(record)
    expected = str(Seq("ATGGCT").translate())
    assert result == expected