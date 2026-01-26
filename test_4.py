# Evaulate the performance of problem_1.py
import pytest
import pandas as pd
import hw_pandas as hw

def test_filtered_stats():
    # Load the expected data to compare
    df = hw.load_dataset()

    # Average Sepal Length when Petal Length > 5.0 cm
    large, small = hw.filtered_stats(df, 'Petal Length (cm)', 5.0, 'Sepal Length (cm)')
    assert large == pytest.approx(6.721, rel=1e-2), "The average Sepal Length for large Petal Length is not correct."
    assert small == pytest.approx(5.476, rel=1e-2), "The average Sepal Length for small Petal Length is not correct."

    # Average Sepal Width when Petal Width > 2.0 cm
    large, small = hw.filtered_stats(df, 'Petal Width (cm)', 2.0, 'Sepal Width (cm)')
    assert large == pytest.approx(3.130, rel=1e-2), "The average Sepal Width for large Petal Width is not correct."
    assert small == pytest.approx(3.045, rel=1e-2), "The average Sepal Width for small Petal Width is not correct."

# Run the test
test_filtered_stats()