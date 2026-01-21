"""
Database Connection Module
Handles connection to MySQL database
"""

import pandas as pd
import mysql.connector
from sqlalchemy import create_engine
from config import DB_CONFIG, CONNECTION_STRING
import warnings
warnings.filterwarnings('ignore')


class DatabaseConnection:
    """Class to handle database connections and queries"""
    
    def __init__(self):
        self.engine = None
        self.connection = None
        
    def connect(self):
        """Establish database connection"""
        try:
            self.engine = create_engine(CONNECTION_STRING)
            self.connection = mysql.connector.connect(**DB_CONFIG)
            print("✓ Database connection established successfully!")
            return True
        except Exception as e:
            print(f"✗ Error connecting to database: {e}")
            print("\nPlease update the database credentials in config.py")
            return False
    
    def execute_query(self, query):
        """Execute SQL query and return results as DataFrame"""
        try:
            df = pd.read_sql(query, self.engine)
            return df
        except Exception as e:
            print(f"Error executing query: {e}")
            return None
    
    def close(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
        if self.engine:
            self.engine.dispose()
        print("Database connection closed.")


def get_db_connection():
    """Helper function to get database connection"""
    db = DatabaseConnection()
    if db.connect():
        return db
    return None
