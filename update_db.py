import database
try:
    conn = database.get_connection()
    cursor = conn.cursor()
    cursor.execute("ALTER TABLE results ADD COLUMN exam_type VARCHAR(50)")
    conn.commit()
    print("Column added.")
except Exception as e:
    print(f"Error: {e}")
finally:
    if conn: conn.close()
