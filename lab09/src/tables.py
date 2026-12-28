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
    """Clean expression data without modifying the original DataFrame."""

    cleaned = df.copy()
    rows_in = len(cleaned)

    # 1. Normalise sample IDs and condition labels
    cleaned["sample"] = cleaned["sample"].str.strip().str.upper()
    cleaned["condition"] = cleaned["condition"].str.strip().str.lower()

    # 2. Convert gene columns to numeric
    genes = _gene_columns(cleaned)

    for gene in genes:
        cleaned[gene] = pd.to_numeric(cleaned[gene], errors="coerce")

    # 3. Remove duplicate samples, keeping the most complete row
    cleaned["_missing_count"] = cleaned[genes].isna().sum(axis=1)

    cleaned = cleaned.sort_values(
        "_missing_count", kind="stable"
    ).drop_duplicates(subset="sample", keep="first")

    duplicates_removed = rows_in - len(cleaned)

    cleaned = cleaned.drop(columns="_missing_count")

    # 4. Remove rows with negative values or invalid conditions
    negative_mask = (cleaned[genes] < 0).any(axis=1)
    invalid_condition = ~cleaned["condition"].isin(VALID_CONDITIONS)

    invalid_mask = negative_mask | invalid_condition
    invalid_removed = int(invalid_mask.sum())

    cleaned = cleaned.loc[~invalid_mask].copy()

    # 5. Fill missing gene values using column median
    missing_filled = int(cleaned[genes].isna().sum().sum())

    for gene in genes:
        median = cleaned[gene].median()
        cleaned[gene] = cleaned[gene].fillna(median)

    # Restore original row order and reset index
    cleaned = cleaned.sort_index().reset_index(drop=True)

    # Create cleaning log
    log = {
        "rows_in": rows_in,
        "rows_out": len(cleaned),
        "duplicates_removed": duplicates_removed,
        "invalid_removed": invalid_removed,
        "missing_filled": missing_filled,
    }

    return cleaned, log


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
