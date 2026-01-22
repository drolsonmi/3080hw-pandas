# Homework: Pandas
In this assignment, you will have the opportunity to practice with Pandas. In the file `hw_pandas.py`, create 4 different functions to work with the Iris dataset. You will be asked to demonstrate that you can do the following:
* Load data correctly
* Calculate basic statistics in python
* Filter data

The iris dataset is included in your repository.

In each function, you need to include a docstring. A docstring helps users to understand how a function works. Include a docstring using triple-quotation marks

```python
def my_function(a,b):
    """
    This function takes two values and runs them through 2^x, then returns the product of the two results.
    Input: a, b - float values
    Output: prod - float values
    """
```

When users want to know more about the function, then can run `my_function?` in the python prompt, and it will output the docstring to help users know how the function works.

## Instructions
1. Function 1 called `def load_dataset():`
    * Load the `iris` dataset (in the `./data/` folder)
        * You are not allowed to modify the dataset in any way. Load the data properly with the given file as-is.
    * Name the columns `Petal Length (cm)`, `Petal Width (cm)`, `Sepal Length (cm)`, `Sepal Width (cm)`, and `Species`
        * Make sure the spelling is exactly right

2. Function 2 called `def find_stats(x, var):` where `x` is the iris dataframe and `var` is the variable/column name
    * Calculate the means and standard deviations for each of the 4 variables 
    * Hint: Look at the `.std()` function to find out how to provide the degrees of freedom. To indicate this is a sample, we want 1 degree of freedom.
    * Function should return the mean and the standard deviation in that order
    
3. Function 3 called `def species_stats(x,s):` where `x` is the dataset and `s` is the species in question
    * Calculate the mean Petal Length and Petal Width for each of the 3 species
    * Use filtering to do a calculation only for each species
        * You could do this as a for-loop: `for species in ['setosa', 'virginica', 'versicolor']:`. It's not required, but you can give it a try. (It will be useful later on in the semester if you can figure it out.)
    * Function should return the mean petal length and the mean petal width in that order

4. Function 4 called `def filtered_stats(df, filter_var, val, measure_var):` where `df` is the dataset, `filter_var` is the variable being filtered, `val` is the filtered value, and `var` is the variable being measured
    * The function should select data where the filter-variable is above the value, and calculate an average of the measure-variable
    * The function should also calculate an average of the measure-variable when the filter-variable is *below* the value
    * The function should then return the above-avg-value and the below-avg-value in that order

## Rubric
| Criterion  | Points | Description                                                      |
| :--------- | :----: | :--------------------------------------------------------------- |
| Function 1 | 4      | Dataset loads properly with columns correctly named              |
| Function 2 | 4      | Mean and Standard Deviation of all 4 variables found correctly   |
| Function 3 | 4      | Average Petal Length and Width found correctly for all 3 species |
| Function 4 | 4      | Fiters work correctly and give the correct averages              |
| Docstrings | 4      | Each function has a docstring included                           |