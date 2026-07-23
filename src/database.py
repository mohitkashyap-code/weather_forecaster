# Import libraries
import duckdb
import logging

from src.config import DB_PATH

# Configure logging
logging.basicConfig(level=logging.INFO)

# Database functions
def get_connection():
    """
    Get a connection to the DuckDB database.
    """
    try:
        return duckdb.connect(str(DB_PATH))
    except duckdb.Error as e:
        logging.error(f"Error connecting to the database: {e}")
        raise

# Initialize the database
def initialize_database():
    """
    Initialize the DuckDB database by creating necessary tables.
    """
    conn = None
    try:
        conn = get_connection()

        # Create a table for weather data if it doesn't exist
        conn.execute("""
            CREATE TABLE IF NOT EXISTS weather (
                date DATE PRIMARY KEY,
                temperature_max DOUBLE,
                temperature_min DOUBLE,
                temperature_mean DOUBLE,
                precipitation DOUBLE
            )
        """)
        logging.info("Database initialized successfully.")
    except duckdb.Error as e:
        logging.error(f"Error initializing the database: {e}")
        raise

    # Commit changes and close the connection
    finally:
        if conn:
            conn.close()

# Show table (Testing)
def show_database():
    """
    Show the DuckDB database.
    """
    conn = get_connection()

    # Show the table for weather data
    df = conn.execute("""
        SELECT * FROM weather
    """).df()

    print(df)

    # Commit changes and close the connection
    conn.close()