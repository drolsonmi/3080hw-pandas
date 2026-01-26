# Evaulate the performance of problem_1.py
import pytest
import pandas as pd
import hw_pandas as hw

def test_find_stats():
    # Load the expected data to compare
    df = hw.load_dataset()

    # Check Petal Length stats
    var_mean, var_std = hw.find_stats(df, 'Petal Length (cm)')
    assert var_mean == pytest.approx(3.758, rel=1e-2), "The Petal Length average is not correct."
    assert var_std == pytest.approx(1.765, rel=1e-2), "The Petal Length standard deviation is not correct."

    # Check Petal Width stats
    var_mean, var_std = hw.find_stats(df, 'Petal Width (cm)')
    assert var_mean == pytest.approx(1.199, rel=1e-2), "The Petal Width average is not correct."
    assert var_std == pytest.approx(0.762, rel=1e-2), "The Petal Width standard deviation is not correct."

    # Check Sepal Length stats
    var_mean, var_std = hw.find_stats(df, 'Sepal Length (cm)')
    assert var_mean == pytest.approx(5.843, rel=1e-2), "The Sepal Length average is not correct."
    assert var_std == pytest.approx(0.828, rel=1e-2), "The Sepal Length standard deviation is not correct."

    # Check Sepal Width stats
    var_mean, var_std = hw.find_stats(df, 'Sepal Width (cm)')
    assert var_mean == pytest.approx(3.057, rel=1e-2), "The Sepal Width average is not correct."
    assert var_std == pytest.approx(0.435, rel=1e-2), "The Sepal Width standard deviation is not correct."

# Run the test
test_find_stats()