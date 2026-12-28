import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from src.plots import plot_gc_histogram, plot_group_scatter, plot_qc_counts

def test_histogram_labels_and_reuses_axes():
    fig, ax = plt.subplots()
    out = plot_gc_histogram([40, 50, 60], ax=ax)
    assert out is ax and ax.get_xlabel() == "GC content (%)"
 
 
def test_bar_chart_starts_at_zero():
    ax = plot_qc_counts({"pass": 4, "review": 4, "reject": 2})
    assert [p.get_height() for p in ax.patches] == [4, 4, 2]
    assert ax.get_ylim()[0] == 0
 
 
def test_scatter_groups_and_labels():
    import pandas as pd

    df = pd.DataFrame({
        "gene_A": [10, 20, 30, 40],
        "gene_B": [15, 25, 35, 45],
        "condition": ["control", "control", "treated", "treated"],
    })

    fig, ax = plt.subplots()
    out = plot_group_scatter(
        df, "gene_A", "gene_B", "condition", ax=ax
    )

    assert out is ax
    assert ax.get_xlabel() == "gene_A"
    assert ax.get_ylabel() == "gene_B"
    assert len(ax.collections) == 2

    legend_labels = [
        text.get_text() for text in ax.get_legend().get_texts()
    ]
    assert set(legend_labels) == {"control", "treated"}

    plt.close(fig)