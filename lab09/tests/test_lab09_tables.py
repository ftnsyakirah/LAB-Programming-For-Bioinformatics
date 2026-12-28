import pandas as pd
import pytest
 
from src.tables import clean_expression, load_expression, merge_metadata
 
META = pd.read_csv("data/sample_metadata.csv")
CLEAN, _ = clean_expression(load_expression("data/expression_raw.csv"))
 
def test_clean_expression_log():
    raw = load_expression("data/expression_raw.csv")

    cleaned, log = clean_expression(raw)

    assert len(cleaned) == 23
    assert log == {
        "rows_in": 25,
        "rows_out": 23,
        "duplicates_removed": 1,
        "invalid_removed": 1,
        "missing_filled": 2,
    }


def test_clean_expression_does_not_modify_input():
    raw = load_expression("data/expression_raw.csv")
    original = raw.copy(deep=True)

    clean_expression(raw)

    pd.testing.assert_frame_equal(raw, original)


def test_clean_expression_is_idempotent():
    raw = load_expression("data/expression_raw.csv")

    cleaned, _ = clean_expression(raw)
    cleaned_again, log = clean_expression(cleaned)

    pd.testing.assert_frame_equal(cleaned, cleaned_again)

    assert log["duplicates_removed"] == 0
    assert log["invalid_removed"] == 0
    assert log["missing_filled"] == 0