"""Week 12 - Biopython for records, translation, alignment, ORFs and FASTQ filtering."""
from pathlib import Path

from Bio import SeqIO
from Bio.Align import PairwiseAligner
from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction


def read_records(path, fmt: str = "fasta") -> list:
    """Read all records of a file in the given format (fasta, fastq, genbank...)."""
    raise NotImplementedError("TODO: implement read_records")


def translate_record(record, to_stop: bool = True) -> str:
    """Translate a record; trailing bases that do not fill a codon are ignored."""
    raise NotImplementedError("TODO: implement translate_record")


def gc_table(records) -> list[dict]:
    """One row per record with id, length and GC percentage (2 decimals)."""
    raise NotImplementedError("TODO: implement gc_table")


def pairwise_score(a: str, b: str, mode: str = "global") -> float:
    """Alignment score with match +2, mismatch -1, gap open -2, gap extend -0.5."""
    raise NotImplementedError("TODO: implement pairwise_score")


def find_orfs(seq: str, min_aa: int = 30) -> list[tuple[int, int, str]]:
    """Find ATG...stop open reading frames on both strands.

    Returns (start, strand, protein) tuples sorted by strand then start. start
    is the 0-based nucleotide index on that strand (the reverse complement for
    strand -1). Only ORFs that end in a stop codon and have at least min_aa
    amino acids are reported.
    """
    raise NotImplementedError("TODO: implement find_orfs")


def filter_fastq(in_path, out_path, min_mean_q: float = 20.0) -> int:
    """Keep reads whose mean Phred quality is at least min_mean_q; return how many."""
    raise NotImplementedError("TODO: implement filter_fastq")
