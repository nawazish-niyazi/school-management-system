import sqlite3
import random
import sys
import os
from datetime import date, timedelta

# Import database configuration
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import database

classes = ["KG", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]
sections = ["A", "B", "C", "D", "E"]
subjects = ["Mathematics", "Science", "English", "History", "Geography", "Computer Science", "Physics", "Chemistry", "Biology", "Physical Education", "Hindi", "French", "Art"]

female_names = ["Priya", "Neha", "Sneha", "Anjali", "Pooja", "Sunita", "Anita", "Asha", "Meera", "Geeta", "Rani", "Seema", "Rekha", "Kavita", "Swati", "Shikha", "Divya", "Jyoti", "Kirti", "Bhavna", "Ritu", "Monika"]
male_names = ["Rahul", "Amit", "Rohit", "Vikram", "Karan", "Suresh", "Ramesh", "Ravi", "Kiran", "Vijay", "Ajay", "Sanjay", "Raj", "Arun", "Dinesh", "Mohan", "Gaurav", "Nitin", "Manish", "Prakash", "Ashok", "Anil", "Sunil", "Deepak"]

surnames = ["Sharma", "Verma", "Gupta", "Singh", "Kumar", "Patel", "Jain", "Mehta", "Chauhan", "Yadav", "Rajput", "Agarwal", "Mishra", "Pandey", "Tiwari", "Das", "Bose", "Ghosh", "Datta", "Nair", "Pillai", "Reddy", "Rao", "Iyer", "Sen", "Roy", "Malhotra", "Kapoor", "Chopra", "Bhatia", "Sethi", "Kohli", "Ahuja", "Narayan"]

def get_random_date(start_year, end_year):
    start_date = date(start_year, 1, 1)
    end_date = date(end_year, 12, 31)
    time_between_dates = end_date - start_date
    days_between_dates = time_between_dates.days
    random_number_of_days = random.randrange(days_between_dates)
    return start_date + timedelta(days=random_number_of_days)

def get_random_phone():
    return f"+91 {random.randint(7000000000, 9999999999)}"

def seed_students():
    conn = database.get_connection()
    if not conn:
        print("Could not connect to database")
        return
        
    try:
        cursor = conn.cursor()
        print("Clearing old demo student data...")
        cursor.execute("DELETE FROM students")
        cursor.execute("DELETE FROM sqlite_sequence WHERE name='students'")
        conn.commit()
        
        print("Generating and inserting demo student data... This may take a moment.")
        insert_query = "INSERT INTO students (name, roll_no, class, section, gender, dob, phone, address) VALUES (?, ?, ?, ?, ?, ?, ?, ?)"
        
        total_inserted = 0
        for c in classes:
            for s in sections:
                used_names = set()
                roll_counter = 1
                
                while len(used_names) < 25:
                    is_female = random.choice([True, False])
                    fname = random.choice(female_names) if is_female else random.choice(male_names)
                    lname = random.choice(surnames)
                    full_name = f"{fname} {lname}"
                    
                    if full_name not in used_names:
                        used_names.add(full_name)
                        
                        gender = "Female" if is_female else "Male"
                        dob = get_random_date(2005, 2018).strftime("%Y-%m-%d")
                        phone = get_random_phone()
                        address = f"House {random.randint(1, 999)}, Random Street, City"
                        
                        roll_no_formatted = f"{s}{c}{roll_counter:02d}"
                        
                        cursor.execute(insert_query, (full_name, roll_no_formatted, c, s, gender, dob, phone, address))
                        roll_counter += 1
                        total_inserted += 1
                        
        conn.commit()
        print(f"Successfully seeded {total_inserted} demo students!")
    except Exception as e:
        print(f"Error seeding student data: {e}")
    finally:
        conn.close()

def seed_teachers():
    conn = database.get_connection()
    if not conn:
        print("Could not connect to database")
        return
        
    try:
        cursor = conn.cursor()
        print("Clearing old demo teacher data...")
        cursor.execute("DELETE FROM teachers")
        cursor.execute("DELETE FROM sqlite_sequence WHERE name='teachers'")
        conn.commit()
        
        print("Generating and inserting demo teacher data...")
        insert_query = "INSERT INTO teachers (name, subject, phone, email) VALUES (?, ?, ?, ?)"
        
        total_inserted = 0
        used_names = set()
        
        # We will generate 30 teachers
        while len(used_names) < 30:
            is_female = random.choice([True, False])
            fname = random.choice(female_names) if is_female else random.choice(male_names)
            lname = random.choice(surnames)
            full_name = f"{fname} {lname}"
            
            if full_name not in used_names:
                used_names.add(full_name)
                
                subject = random.choice(subjects)
                phone = get_random_phone()
                email = f"{fname.lower()}.{lname.lower()}@school.com"
                
                cursor.execute(insert_query, (full_name, subject, phone, email))
                total_inserted += 1
                
        conn.commit()
        print(f"Successfully seeded {total_inserted} demo teachers!")
    except Exception as e:
        print(f"Error seeding teacher data: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    seed_students()
    seed_teachers()
