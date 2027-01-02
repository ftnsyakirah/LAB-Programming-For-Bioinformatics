from Bio.Align import PairwiseAligner
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord
from Bio.SeqUtils import gc_fraction

from src.bio_tools import (
    translate_record,
    gc_table,
    pairwise_score,
)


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


def test_alignment_agreement():
    """Compare our alignment score with Biopython."""
    a = "ACGT"
    b = "ACGA"

    result = pairwise_score(a, b)

    aligner = PairwiseAligner()
    aligner.mode = "global"
    aligner.match_score = 2.0
    aligner.mismatch_score = -1.0
    aligner.open_gap_score = -2.0
    aligner.extend_gap_score = -0.5

    expected = aligner.score(a, b)

    assert result == expected