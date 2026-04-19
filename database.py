import sqlite3
import os

def get_connection():
    try:
        # Connect to local SQLite file
        db_path = os.path.join(os.path.dirname(__file__), "school.db")
        conn = sqlite3.connect(db_path)
        return conn
    except sqlite3.Error as e:
        print(f"Error connecting to SQLite: {e}")
        return None

def initialize_database():
    try:
        db_path = os.path.join(os.path.dirname(__file__), "school.db")
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # SQLite doesn't need "CREATE DATABASE" or "USE"
        
        # Create Tables
        tables = [
            """
            CREATE TABLE IF NOT EXISTS students (
                student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                roll_no TEXT UNIQUE,
                class TEXT,
                section TEXT,
                gender TEXT,
                dob TEXT,
                phone TEXT,
                address TEXT
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS teachers (
                teacher_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                subject TEXT,
                phone TEXT,
                email TEXT
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS subjects (
                subject_id INTEGER PRIMARY KEY AUTOINCREMENT,
                subject_name TEXT,
                class TEXT,
                teacher_name TEXT
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS fees (
                fee_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER,
                amount REAL,
                status TEXT,
                payment_date TEXT,
                FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS attendance (
                attendance_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER,
                date TEXT,
                status TEXT,
                FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS results (
                result_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER,
                subject TEXT,
                marks INTEGER,
                total_marks INTEGER,
                exam_type TEXT,
                FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE,
                password TEXT,
                role TEXT
            )
            """
        ]
        
        for table in tables:
            cursor.execute(table)
            
        # Create default admin user if none exists
        cursor.execute("SELECT COUNT(*) FROM users")
        if cursor.fetchone()[0] == 0:
            cursor.execute("INSERT INTO users (username, password, role) VALUES ('admin', 'admin123', 'admin')")
            
        conn.commit()
        cursor.close()
        conn.close()
        print("Database initialized successfully.")
    except sqlite3.Error as e:
        print(f"Error initializing database: {e}")

if __name__ == "__main__":
    initialize_database()

