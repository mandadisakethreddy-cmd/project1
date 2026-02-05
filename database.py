import mysql.connector
from mysql.connector import Error

def get_db_connection():
    """Connects to the MySQL database."""
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='12345',  # Default XAMPP/WAMP password is often empty. Update if needed.
            database='resume_builder'
        )
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def init_db():
    """Initializes the database and tables."""
    # First, connect to MySQL server (no DB selected) to create the DB if it doesn't exist
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='12345'
        )
        if conn.is_connected():
            cursor = conn.cursor()
            cursor.execute("CREATE DATABASE IF NOT EXISTS resume_builder")
            print("Database 'resume_builder' checked/created.")
            cursor.close()
            conn.close()

        # Now connect to the DB and create tables
        conn = get_db_connection()
        if conn and conn.is_connected():
            cursor = conn.cursor()
            
            # Users Table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    full_name VARCHAR(100) NOT NULL,
                    email VARCHAR(100) NOT NULL UNIQUE,
                    password VARCHAR(255) NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')

            # Resumes Table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS resumes (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_id INT NOT NULL,
                    data JSON,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                )
            ''')
            
            print("Tables 'users' and 'resumes' checked/created.")
            cursor.close()
            conn.close()
    except Error as e:
        print(f"Database initialization error: {e}")

if __name__ == '__main__':
    init_db()
