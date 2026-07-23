#!/usr/bin/env python

# Import libraries
from src.database import initialize_database
from src.database import show_database # Testing only

# Main function
def main():
    """
    Main function to initialize the database.
    """
    initialize_database()

    show_database()  # Testing only
    
# App entry point
if __name__ == "__main__":
    main()