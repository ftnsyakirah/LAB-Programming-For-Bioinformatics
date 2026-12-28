"""Weeks 9-10 - cleaning, validating, merging and summarising expression tables (pandas 3)."""
import pandas as pd

VALID_CONDITIONS = frozenset({"treated", "control"})


def _gene_columns(df: pd.DataFrame) -> list[str]:
    return [c for c in df.columns if str(c).startswith("gene_")]


def load_expression(path) -> pd.DataFrame:
    """Read an expression CSV. The file on disk is never modified."""
    return pd.read_csv(path)


def validate_table(df: pd.DataFrame) -> list[str]:
    """Return a list of problems without modifying the input."""
    problems = []

    # Check required columns
    for col in ["sample", "condition"]:
        if col not in df.columns:
            problems.append(f"missing column: {col}")

    if problems:
        return problems

    # Check duplicate sample IDs
    samples = df["sample"].astype("string").str.strip().str.upper()
    duplicates = sorted(
        samples[samples.duplicated(keep=False)].dropna().unique().tolist()
    )

    if duplicates:
        problems.append(f"duplicate sample ids: {', '.join(duplicates)}")

    # Check negative and missing gene values
    for gene in _gene_columns(df):
        values = pd.to_numeric(df[gene], errors="coerce")

        negative_count = int((values < 0).sum())
        missing_count = int(values.isna().sum())

        if negative_count:
            problems.append(f"{gene}: {negative_count} negative values")

        if missing_count:
            problems.append(f"{gene}: {missing_count} missing values")

    # Check condition labels
    conditions = df["condition"].astype("string")
    normalised = conditions.str.strip().str.lower()

    changed_count = int(
        (conditions.notna() & (conditions != normalised)).sum()
    )

    if changed_count:
        problems.append(f"condition: {changed_count} labels need normalising")

    # Check unknown conditions
    unknown = sorted(
        normalised[
            normalised.notna() & ~normalised.isin(VALID_CONDITIONS)
        ].unique().tolist()
    )

    if unknown:
        problems.append(f"condition: unknown labels {unknown}")

    return problems


def clean_expression(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """Return (cleaned copy, log). The input is never modified.

    Order matters: normalise ids and labels, convert numbers, resolve
    duplicates (keep the most complete row, first on a tie), drop impossible
    rows (negative expression, unknown condition), then fill remaining gaps
    with the column median.
    """
    raise NotImplementedError("TODO: implement clean_expression")


def merge_metadata(expr: pd.DataFrame, meta: pd.DataFrame) -> pd.DataFrame:
    """Attach metadata to expression rows (one row per sample on both sides).

    Raises:
        ValueError: if an expression sample has no metadata row.
    """
    missing = set (expr["sample"]) - set(meta["sample"])
    if missing:
        raise ValueError(f"samples without metadata: {sorted(missing)}")
    return expr.merge(
        meta, on="sample", how="left", validate="one_to_one", suffixes=("", "_meta")
    )


def group_summary(df: pd.DataFrame, by: str, cols: list[str]) -> pd.DataFrame:
    """Mean, standard deviation and count of each column per group."""
    agg = df.groupby(by)[cols].agg(["mean", "std", "count"])
    agg.columns = [f"{col}_{stat}" for col, stat in agg.columns]
    return agg.reset_index()


def to_long(df: pd.DataFrame, id_cols: list[str], value_name: str = "expression") -> pd.DataFrame:
    """Wide gene columns to a long table with columns gene and value_name."""
    return df.melt(
        id_vars=id_cols,
        value_vars=_gene_columns(df),
        var_name="gene",
        value_name=value_name,
    )
