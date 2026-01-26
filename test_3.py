# Evaulate the performance of problem_1.py
import pytest
import pandas as pd
import hw_pandas as hw

def test_species_stats():
    # Load the expected data to compare
    df = hw.load_dataset()

    # Stats for Setosa
    length_mean, width_mean = hw.species_stats(df, '"Setosa"')
    assert length_mean == pytest.approx(1.464, rel=1e-2), "The Setosa Petal Length average is not correct."
    assert width_mean == pytest.approx(0.246, rel=1e-2), "The Setosa Petal Width average is not correct."

    # Stats for Virginica
    length_mean, width_mean = hw.species_stats(df, '"Virginica"')
    assert length_mean == pytest.approx(5.552, rel=1e-2), "The Virginica Petal Length average is not correct."
    assert width_mean == pytest.approx(2.026, rel=1e-2), "The Virginica Petal Width average is not correct."

    # Stats for Versicolor
    length_mean, width_mean = hw.species_stats(df, '"Versicolor"')
    assert length_mean == pytest.approx(4.26, rel=1e-2), "The Versicolor Petal Length average is not correct."
    assert width_mean == pytest.approx(1.326, rel=1e-2), "The Versicolor Petal Width average is not correct."

# Run the test
test_species_stats()