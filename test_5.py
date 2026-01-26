# Evaulate the performance of problem_1.py
import pytest
import pandas as pd
import hw_pandas as hw

def test_docstrings():
    # Check that each function has a docstring
    assert hw.load_dataset.__doc__ != None, "The load_dataset function is missing a docstring."
    assert hw.find_stats.__doc__ != None, "The find_stats function is missing a docstring."
    assert hw.extract_table_rows.__doc__ != None, "The extract_table_rows function is missing a docstring."
    assert hw.filtered_stats.__doc__ != None, "The filtered_stats function is missing a docstring."

test_docstrings()