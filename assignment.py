import pandas as pd

def prepare_data_with_sql_and_pandas(db_connection):
  """
  Prepares data by integrating SQL queries with pandas transformations.

  This function demonstrates a workflow where:
  1. SQL is used for initial data extraction and filtering.
  2. Pandas is used for further cleaning and feature engineering.

  Args:
    db_connection: An active database connection object.

  Returns:
    A prepared and cleaned pandas DataFrame.
  """
  # Task 1 & 2: Write and execute a SQL query to get IT employees older than 30
  # Hint: Use pd.read_sql_query() with a SELECT statement and a WHERE clause
  sql_query = """
    -- Your SQL query here
  """
  df = None
  # Your code here

  # Task 3: Create the 'salary_in_k' column
  # Hint: Divide the salary column by 1000
  # Your code here

  # Task 4: Clean the email column
  # Hint: Convert the email column to lowercase
  # Your code here

  return df
