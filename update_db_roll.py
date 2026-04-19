import database
try:
    conn = database.get_connection()
    cursor = conn.cursor()
    cursor.execute("ALTER TABLE students ADD UNIQUE (roll_no)")
    conn.commit()
    print("Unique constraint added to roll_no.")
except Exception as e:
    print(f"Error: {e}")
finally:
    if conn: conn.close()
