"""Week 12 - Biopython for records, translation, alignment, ORFs and FASTQ filtering."""
from pathlib import Path

from Bio import SeqIO
from Bio.Align import PairwiseAligner
from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction


def read_records(path, fmt: str = "fasta") -> list:
    """Read all records of a file in the given format (fasta, fastq, genbank...)."""
    return list(SeqIO.parse(path, fmt))


def translate_record(record, to_stop: bool = True) -> str:
    """Translate a record; trailing bases that do not fill a codon are ignored."""
    seq = record.seq
    seq = seq[: len(seq) // 3 * 3]
    return str(seq.translate(to_stop=to_stop))


def gc_table(records) -> list[dict]:
    """One row per record with id, length and GC percentage (2 decimals)."""
    return [
        {"id": r.id, "length": len(r.seq),
         "gc_percent": round(gc_fraction(r.seq) * 100, 2)}
        for r in records
    ]


def pairwise_score(a: str, b: str, mode: str = "global") -> float:
    """Alignment score with match +2, mismatch -1, gap open -2, gap extend -0.5."""
    if mode not in ("global", "local"):
        raise ValueError("mode must be 'global' or 'local'")
    aligner = PairwiseAligner()
    aligner.mode = mode
    aligner.match_score = 2.0
    aligner.mismatch_score = -1.0
    aligner.open_gap_score = -2.0
    aligner.extend_gap_score = -0.5
    return float(aligner.score(a.upper(), b.upper()))


def find_orfs(seq: str, min_aa: int = 30) -> list[tuple[int, int, str]]:
    """Find ORFs in all three reading frames on both DNA strands.

    An ORF starts at the first M within a stop-to-stop region
    and ends at the next stop codon.

    The start position is 0-based on the strand being examined.
    Only complete ORFs with at least min_aa amino acids are returned.
    """
    results = []

    dna = Seq(seq.upper())

    strands = [
        (1, dna),
        (-1, dna.reverse_complement())
    ]

    for strand, sequence in strands:
        for frame in range(3):

            frame_seq = sequence[frame:]
            frame_seq = frame_seq[:len(frame_seq) // 3 * 3]

            protein = str(frame_seq.translate())

            aa_index = 0

            parts = protein.split("*")

            for part in parts[:-1]:

                m_pos = part.find("M")

                if m_pos != -1:

                    orf_protein = part[m_pos:]

                    if len(orf_protein) >= min_aa:

                        start = frame + 3 * (aa_index + m_pos)

                        results.append(
                            (start, strand, orf_protein)
                        )

                aa_index += len(part) + 1

    results.sort(key=lambda x: (-x[1], x[0]))

    return results


def filter_fastq(in_path, out_path, min_mean_q: float = 20.0) -> int:
    """Keep reads whose mean Phred quality is at least min_mean_q; return how many."""
    kept = [
        rec
        for rec in SeqIO.parse(in_path, "fastq")
        if sum(rec.letter_annotations["phred_quality"])
        / len(rec)
        >= min_mean_q
    ]
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    SeqIO.write(kept, out_path, "fastq")
    return len(kept)
