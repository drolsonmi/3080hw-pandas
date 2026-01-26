# Evaulate the performance of problem_1.py
import pytest
import pandas as pd
import hw_pandas as hw

def test_load_dataset(df):
    # Load the expected data to compare
    df = hw.load_dataset()
    
    # Check shape
    assert df.shape == (150, 5), "The DataFrame shape is incorrect."

    # Check values
    assert df.loc[0, 'Sepal Width (cm)'] == pytest.approx(3.5, rel=1e-2), "A value in the Sepal Width column is not correct. This may mean other values are incorrect."
    assert df.loc[3, 'Petal Length (cm)'] == pytest.approx(1.5, rel=1e-2), "A value in the Petal Length column is not correct. This may mean other values are incorrect."

    # Check column names
    expected_columns = ['Sepal Length (cm)', 'Sepal Width (cm)', 'Petal Length (cm)', 'Petal Width (cm)', 'Species']
    assert list(df.columns) == expected_columns, "Column names do not match the expected names."

# Run the test
test_load_dataset(df)