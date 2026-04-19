import sqlite3
import random
import sys
import os

# Import database configuration
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import database

subjects = ["Mathematics", "Science", "English", "History", "Geography"]
exam_types = ["Mid-Term", "Final Exam"]

def seed_results():
    conn = database.get_connection()
    if not conn:
        print("Could not connect to database")
        return
        
    try:
        cursor = conn.cursor()
        
        print("Clearing old demo results data...")
        cursor.execute("DELETE FROM results")
        cursor.execute("DELETE FROM sqlite_sequence WHERE name='results'")
        conn.commit()
        
        print("Fetching students...")
        cursor.execute("SELECT student_id FROM students")
        students = cursor.fetchall()
        
        print(f"Generating results for {len(students)} students... This may take a minute.")
        insert_query = "INSERT INTO results (student_id, subject, marks, total_marks, exam_type) VALUES (?, ?, ?, ?, ?)"
        
        total_inserted = 0
        total_marks = 100
        
        data_to_insert = []
        for (sid,) in students:
            # We will give them results for 5 core subjects for a generic Mid-Term exam
            for sub in subjects:
                # Generate a semi-realistic score from 35 (passing) to 100
                marks_obtained = random.randint(35, 100)
                data_to_insert.append((sid, sub, marks_obtained, total_marks, "Mid-Term"))
                total_inserted += 1
                
        # Insert the records efficiently using executemany in chunks
        chunk_size = 1000
        for i in range(0, len(data_to_insert), chunk_size):
            cursor.executemany(insert_query, data_to_insert[i:i+chunk_size])
        
        conn.commit()
        print(f"Successfully seeded {total_inserted} result records (5 subjects per student for Mid-Term)!")
    except Exception as e:
        print(f"Error seeding result data: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    seed_results()
