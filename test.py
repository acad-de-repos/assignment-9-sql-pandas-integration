import unittest
import pandas as pd
from sqlalchemy import create_engine, text
from assignment import prepare_data_with_sql_and_pandas

class TestSQLPandasIntegration(unittest.TestCase):
    def setUp(self):
        """Set up a temporary in-memory SQLite database for testing"""
        self.engine = create_engine('sqlite:///:memory:')
        self.connection = self.engine.connect()

        # Create and populate the employees table
        self.connection.execute(text("""
        CREATE TABLE employees (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER,
            department TEXT,
            salary INTEGER,
            email TEXT
        );
        """))
        self.connection.execute(text("""
        INSERT INTO employees (id, name, age, department, salary, email) VALUES
        (1, 'Alice', 32, 'IT', 80000, 'ALICE@example.com'),
        (2, 'Bob', 28, 'IT', 72000, 'bob@example.com'),
        (3, 'Charlie', 35, 'HR', 95000, 'charlie@example.com'),
        (4, 'David', 42, 'IT', 120000, 'DAVID@EXAMPLE.COM');
        """))
        self.connection.commit()

    def tearDown(self):
        """Close the database connection after each test"""
        self.connection.close()

    def test_prepare_data_with_sql_and_pandas(self):
        """Test the entire data preparation process"""
        df = prepare_data_with_sql_and_pandas(self.connection)

        # Test that a DataFrame is returned
        self.assertIsInstance(df, pd.DataFrame)

        # Test the SQL filtering
        self.assertEqual(df.shape[0], 2)
        self.assertTrue(all(df['age'] > 30))
        self.assertTrue(all(df['department'] == 'IT'))

        # Test the pandas transformations
        self.assertIn('salary_in_k', df.columns)
        self.assertEqual(df.loc[df['name'] == 'Alice', 'salary_in_k'].iloc[0], 80.0)
        self.assertEqual(df.loc[df['name'] == 'Alice', 'email'].iloc[0], 'alice@example.com')

if __name__ == '__main__':
    unittest.main()
