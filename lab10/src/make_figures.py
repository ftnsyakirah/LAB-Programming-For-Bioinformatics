"""Generate Lab 10 report figures from QC and expression data."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd

from plots import (
    plot_gc_histogram,
    plot_group_scatter,
    plot_qc_counts,
    save_figure,
)


def main():
    """Read data and save the three report figures."""

    # Read input CSV files
    qc = pd.read_csv("data/qc_records.csv")
    expression = pd.read_csv("data/expression_ml.csv")

    # 1. GC histogram for all QC records
    fig, ax = plt.subplots()
    plot_gc_histogram(qc["gc_percent"], ax=ax)
    save_figure(fig, "results/gc_hist.png", dpi=150)
    plt.close(fig)

    # 2. Gene expression scatter plot by condition
    fig, ax = plt.subplots()
    plot_group_scatter(
        expression,
        "gene_A",
        "gene_B",
        "condition",
        ax=ax,
    )
    save_figure(fig, "results/group_scatter.png", dpi=150)
    plt.close(fig)

    # 3. QC pass and flagged counts
    passed = (
        (qc["length"] >= 500)
        & (qc["n_count"] <= 10)
    ).sum()

    flagged = len(qc) - passed

    counts = {
        "pass": int(passed),
        "flagged": int(flagged),
    }

    fig, ax = plt.subplots()
    plot_qc_counts(counts, ax=ax)
    save_figure(fig, "results/qc_counts.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
