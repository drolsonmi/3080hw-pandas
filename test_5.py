# Evaulate the performance of problem_1.py
import pytest
import pandas as pd
import hw_pandas as hw


assert hw.load_dataset.__doc__ != None, "The load_dataset function is missing a docstring."
assert hw.find_stats.__doc__ != None, "The find_stats function is missing a docstring."
assert hw.species_stats.__doc__ != None, "The species_stats function is missing a docstring."
assert hw.filtered_stats.__doc__ != None, "The filtered_stats function is missing a docstring."