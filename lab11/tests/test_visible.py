from pathlib import Path

import pytest
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord

from bio_tools import filter_fastq, find_orfs, gc_table, pairwise_score, read_records, translate_record

DATA = Path(__file__).resolve().parents[1] / "data"


def test_read_records_visible():
    recs = read_records(DATA / "amplicons.fasta")
    assert len(recs) == 6 and recs[0].id == "ISO_001"


def test_translate_record_visible():
    assert translate_record(SeqRecord(Seq("ATGGCTAAATAAGGG"), id="x")) == "MAK"


def test_gc_table_visible():
    row = gc_table(read_records(DATA / "amplicons.fasta"))[0]
    assert row["id"] == "ISO_001" and row["length"] == 141 and 0 <= row["gc_percent"] <= 100


def test_pairwise_score_visible():
    assert pairwise_score("ACGT", "ACGT") == pytest.approx(8.0)


def test_orfs_and_filter_visible(tmp_path):
    assert find_orfs("ATG" + "GCT" * 35 + "TAA") == [(0, 1, "M" + "A" * 35)]
    assert filter_fastq(DATA / "reads.fastq", tmp_path / "good.fastq") == 6
