# SQL and Pandas Integration for Data Preparation Assignment

## Problem Description

In this assignment, you will practice integrating SQL queries with pandas to perform data preparation tasks. You will use SQL to extract and filter data from a database and then use pandas to perform further cleaning and transformation. This assignment highlights the powerful combination of SQL and pandas for efficient data manipulation.

## Learning Objectives

By completing this assignment, you will learn:
- How to execute SQL queries from within a Python script and load the results into a pandas DataFrame
- How to use SQL for initial data filtering and selection
- How to use pandas for more complex data transformations and cleaning
- How to combine the strengths of both SQL and pandas in a single workflow

## Setup Instructions

1.  Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```

2.  Make sure you have the following packages installed:
    -   pandas (>=1.3.0)
    -   sqlalchemy (>=1.4.0)

## Instructions

1.  Open the `assignment.py` file.
2.  You will find a function definition: `prepare_data_with_sql_and_pandas(db_connection)`.
3.  The function takes a database connection object as input.
4.  Your tasks are to:
    *   **Task 1**: Write a SQL query to select all employees from the 'IT' department who are older than 30.
    *   **Task 2**: Execute the SQL query and load the results into a pandas DataFrame.
    *   **Task 3**: In pandas, create a new column `salary_in_k` which represents the salary in thousands (i.e., salary / 1000).
    *   **Task 4**: In pandas, clean the `email` column by converting it to lowercase.
    *   **Task 5**: Return the final cleaned and transformed DataFrame.

## Hints

*   Use `pd.read_sql_query()` to execute your SQL query and load the data into a DataFrame.
*   For Task 3, you can perform the calculation directly on the pandas column.
*   For Task 4, use the `.str.lower()` method on the `email` column.

## Testing Your Solution

Run the test file to verify your implementation:

```bash
python test.py
```

The tests will check:

-   That the function returns a pandas DataFrame
-   That the initial filtering with SQL is correct
-   That the transformations in pandas are applied correctly
-   That the final DataFrame has the expected schema and data

## Expected Output

The function should return a pandas DataFrame containing the prepared data, with the new `salary_in_k` column and the cleaned `email` column.

## Sample Data Format

The database will contain an `employees` table with the following columns:

-   `id` (INTEGER)
-   `name` (TEXT)
-   `age` (INTEGER)
-   `department` (TEXT)
-   `salary` (INTEGER)
-   `email` (TEXT)

## Troubleshooting

### Common Errors

-   `DatabaseError`: Check your SQL query for syntax errors.
-   `AttributeError`: Make sure you are using the correct pandas methods on the DataFrame columns.

## Further Exploration (Optional)

*   How would you use a parameterized SQL query to make the department and age filtering more flexible?
*   Explore using pandas to perform more complex data cleaning, such as validating email formats using regular expressions.
*   Can you use SQL to create the `salary_in_k` column directly in the initial query?

## Resources

-   [Pandas `read_sql_query` documentation](https://pandas.pydata.org/docs/reference/api/pandas.read_sql_query.html)
-   [Combining SQL and Pandas for Data Analysis](https://www.datacamp.com/community/tutorials/sql-pandas-tutorial)
-   [A Guide to Data Preparation with Python](https://www.simplilearn.com/tutorials/python-tutorial/data-preparation)
