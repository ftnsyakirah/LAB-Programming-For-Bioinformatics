import numpy as np
import pytest

from src.arrays import zscore_rows

# Test 1: Normal row standardization
def test_zscore_rows_basic():
    x = np.array([[1, 2, 3]])

    result = zscore_rows(x)

    expected = np.array([[-1.22474487, 0.0, 1.22474487]])

    assert result == pytest.approx(expected)

# Test 2: Zero variance row
def test_zscore_rows_zero_variance():
    x = np.array([[5, 5, 5]])

    result = zscore_rows(x)

    expected = np.array([[0.0, 0.0, 0.0]])

    assert np.array_equal(result, expected)

# Test 3: Each row independently standardized
def test_zscore_rows_multiple_rows():
    x = np.array([
        [1, 2, 3],
        [10, 20, 30]
    ])

    result = zscore_rows(x)

    assert np.allclose(result[0], result[1])