import sqlite3
import os
from pathlib import Path

def initialize_database(db_name="portfolio.db"):
    """
    Initialize SQLite database with basic tables.
    
    Args:
        db_name (str): Name of the database file
    
    Returns:
        sqlite3.Connection: Database connection object
    """
    try:
        # Create database file path
        db_path = Path(db_name)
        
        # Connect to SQLite database (creates file if it doesn't exist)
        connection = sqlite3.connect(db_path)
        cursor = connection.cursor()
        
        # Create a sample table (you can modify this as needed)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT,
                technologies TEXT,
                created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create another sample table for skills
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS skills (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                skill_name TEXT NOT NULL UNIQUE,
                proficiency_level TEXT CHECK(proficiency_level IN ('Beginner', 'Intermediate', 'Advanced', 'Expert')),
                category TEXT,
                created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Commit the changes
        connection.commit()
        
        print(f"Database '{db_name}' initialized successfully!")
        print(f"Database location: {db_path.absolute()}")
        
        # Display table information
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        print(f"Created tables: {[table[0] for table in tables]}")
        
        return connection
        
    except sqlite3.Error as e:
        print(f"Error initializing database: {e}")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None

def insert_sample_data(connection):
    """
    Insert some sample data into the database.
    
    Args:
        connection (sqlite3.Connection): Database connection object
    """
    if not connection:
        print("No database connection available")
        return
    
    try:
        cursor = connection.cursor()
        
        # Insert sample projects
        sample_projects = [
            ("Portfolio Website", "Personal portfolio showcasing projects and skills", "HTML, CSS, JavaScript, Python"),
            ("Task Manager App", "A web-based task management application", "React, Node.js, MongoDB"),
            ("Data Analysis Project", "Analysis of sales data using Python", "Python, Pandas, Matplotlib, Jupyter")
        ]
        
        cursor.executemany('''
            INSERT OR IGNORE INTO projects (name, description, technologies)
            VALUES (?, ?, ?)
        ''', sample_projects)
        
        # Insert sample skills
        sample_skills = [
            ("Python", "Advanced", "Programming Languages"),
            ("JavaScript", "Intermediate", "Programming Languages"),
            ("SQL", "Intermediate", "Databases"),
            ("React", "Beginner", "Frontend Frameworks"),
            ("Git", "Advanced", "Version Control")
        ]
        
        cursor.executemany('''
            INSERT OR IGNORE INTO skills (skill_name, proficiency_level, category)
            VALUES (?, ?, ?)
        ''', sample_skills)
        
        connection.commit()
        print("Sample data inserted successfully!")
        
    except sqlite3.Error as e:
        print(f"Error inserting sample data: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")

def main():
    """
    Main function to initialize the database and optionally add sample data.
    """
    print("Initializing SQLite database for portfolio...")
    
    # Initialize the database
    db_connection = initialize_database()
    
    if db_connection:
        # Ask user if they want to add sample data
        try:
            add_sample = input("\nWould you like to add sample data? (y/n): ").lower().strip()
            if add_sample in ['y', 'yes']:
                insert_sample_data(db_connection)
        except KeyboardInterrupt:
            print("\nSkipping sample data insertion.")
        
        # Close the database connection
        db_connection.close()
        print("Database connection closed.")
    else:
        print("Failed to initialize database.")

if __name__ == "__main__":
    main()
