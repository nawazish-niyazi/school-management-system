import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os
from datetime import date

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import database

class AttendanceWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Manage Attendance")
        self.root.geometry("1000x600")

        bg_col = "#f5f5f5"
        self.root.config(bg=bg_col)

        tk.Label(self.root, text="Class-wise Attendance Management", font=("Arial", 18, "bold"), bg="#0078d7", fg="white").pack(fill=tk.X)

        main_frame = tk.Frame(self.root, bg=bg_col)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Top Frame for Filtering
        filter_frame = tk.Frame(main_frame, bg="white", bd=1, relief=tk.SOLID)
        filter_frame.pack(fill=tk.X, pady=(0, 15))

        lbl_font = ("Arial", 10, "bold")
        ent_font = ("Arial", 10)

        tk.Label(filter_frame, text="Class:", font=lbl_font, bg="white").grid(row=0, column=0, padx=10, pady=15)
        self.class_var = tk.StringVar()
        self.combo_class = ttk.Combobox(filter_frame, textvariable=self.class_var, font=ent_font, width=10, state="normal")
        self.combo_class.grid(row=0, column=1, padx=10, pady=15)

        tk.Label(filter_frame, text="Section:", font=lbl_font, bg="white").grid(row=0, column=2, padx=10, pady=15)
        self.section_var = tk.StringVar()
        self.combo_section = ttk.Combobox(filter_frame, textvariable=self.section_var, font=ent_font, width=10, state="normal")
        self.combo_section.grid(row=0, column=3, padx=10, pady=15)

        tk.Label(filter_frame, text="Date (YYYY-MM-DD):", font=lbl_font, bg="white").grid(row=0, column=4, padx=10, pady=15)
        self.date_var = tk.StringVar()
        self.date_var.set(date.today().strftime("%Y-%m-%d")) # default today
        tk.Entry(filter_frame, textvariable=self.date_var, font=ent_font, width=15, borderwidth=1, relief="solid").grid(row=0, column=5, padx=10, pady=15)

        btn_fetch = tk.Button(filter_frame, text="Fetch Students", font=("Arial", 10, "bold"), bg="#e0e0e0", fg="black", command=self.fetch_students, relief="groove")
        btn_fetch.grid(row=0, column=6, padx=20, pady=15)

        # Populate class/section dropdowns uniquely
        self.populate_dropdowns()

        # Middle Content Frame (Split into left TreeView and right Action panel)
        content_frame = tk.Frame(main_frame, bg=bg_col)
        content_frame.pack(fill=tk.BOTH, expand=True)

        # Left Frame: TreeView
        left_frame = tk.Frame(content_frame, bd=1, relief=tk.SOLID, bg="white")
        left_frame.place(relheight=1, relwidth=0.65)

        scroll_y = ttk.Scrollbar(left_frame, orient=tk.VERTICAL)
        self.student_table = ttk.Treeview(left_frame, columns=("id", "roll", "name", "status"), yscrollcommand=scroll_y.set)
        
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_y.config(command=self.student_table.yview)

        self.student_table.heading("id", text="Student ID")
        self.student_table.heading("roll", text="Roll No")
        self.student_table.heading("name", text="Name")
        self.student_table.heading("status", text="Attendance Status")
        
        self.student_table['show'] = 'headings'
        self.student_table.column("id", width=80)
        self.student_table.column("roll", width=80)
        self.student_table.column("name", width=150)
        self.student_table.column("status", width=120)
        
        self.student_table.pack(fill=tk.BOTH, expand=True)
        self.student_table.bind("<ButtonRelease-1>", self.get_cursor)

        # Right Frame: Action Panel
        right_frame = tk.Frame(content_frame, bd=1, relief=tk.SOLID, bg="white")
        right_frame.place(relx=0.67, relheight=1, relwidth=0.33)

        tk.Label(right_frame, text="Mark Attendance", font=("Arial", 14, "bold"), bg="white").pack(pady=20)

        action_container = tk.Frame(right_frame, bg="white")
        action_container.pack(pady=10, padx=10, fill=tk.X)

        self.sel_student_id = tk.StringVar()
        self.sel_student_name = tk.StringVar()
        self.sel_status = tk.StringVar()

        tk.Label(action_container, text="Student ID:", font=("Arial", 10), bg="white").grid(row=0, column=0, sticky="w", pady=10)
        tk.Entry(action_container, textvariable=self.sel_student_id, state="readonly", font=ent_font, width=15, borderwidth=1, relief="solid").grid(row=0, column=1, pady=10, padx=5)

        tk.Label(action_container, text="Name:", font=("Arial", 10), bg="white").grid(row=1, column=0, sticky="w", pady=10)
        tk.Entry(action_container, textvariable=self.sel_student_name, state="readonly", font=ent_font, width=15, borderwidth=1, relief="solid").grid(row=1, column=1, pady=10, padx=5)

        tk.Label(action_container, text="Status:", font=("Arial", 10), bg="white").grid(row=2, column=0, sticky="w", pady=10)
        cb_status = ttk.Combobox(action_container, textvariable=self.sel_status, font=ent_font, width=13, state="readonly")
        cb_status['values'] = ("Present", "Absent", "Leave")
        cb_status.grid(row=2, column=1, pady=10, padx=5)

        btn_save = tk.Button(right_frame, text="Save For Selected", font=("Arial", 11), bg="#e0e0e0", fg="black", command=self.save_single_attendance, relief="groove")
        btn_save.pack(fill=tk.X, padx=20, pady=10)

        # Bulk Actions
        tk.Label(right_frame, text="Bulk Actions", font=("Arial", 12, "bold"), bg="white").pack(pady=(30, 10))
        btn_mark_all_present = tk.Button(right_frame, text="Mark All 'Unmarked' as Present", font=("Arial", 10), bg="#d4f0d0", fg="black", command=self.mark_all_present, relief="groove")
        btn_mark_all_present.pack(fill=tk.X, padx=20, pady=5)


    def populate_dropdowns(self):
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT DISTINCT class FROM students ORDER BY class")
            classes = [row[0] for row in cursor.fetchall() if row[0]]
            self.combo_class['values'] = classes

            cursor.execute("SELECT DISTINCT section FROM students ORDER BY section")
            sections = [row[0] for row in cursor.fetchall() if row[0]]
            self.combo_section['values'] = sections
        except:
            pass
        finally:
            conn.close()

    def fetch_students(self):
        c = self.class_var.get()
        s = self.section_var.get()
        d = self.date_var.get()

        if not c or not s or not d:
            messagebox.showerror("Error", "Please select Class, Section and Date")
            return

        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            # Fetch students and optionally their attendance for the day
            query = """
                SELECT s.student_id, s.roll_no, s.name, a.status 
                FROM students s 
                LEFT JOIN attendance a ON s.student_id = a.student_id AND a.date = ? 
                WHERE s.class = ? AND s.section = ?
                ORDER BY s.roll_no
            """
            cursor.execute(query, (d, c, s))
            rows = cursor.fetchall()
            
            self.student_table.delete(*self.student_table.get_children())
            for row in rows:
                status = row[3] if row[3] else "Unmarked"
                self.student_table.insert('', tk.END, values=(row[0], row[1], row[2], status))
            
            self.clear_selection()
            
            if not rows:
                messagebox.showinfo("Info", "No students found for this class and section.")
                
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            conn.close()

    def get_cursor(self, ev):
        cursor_row = self.student_table.focus()
        contents = self.student_table.item(cursor_row)
        row = contents['values']
        if row:
            self.sel_student_id.set(row[0])
            self.sel_student_name.set(row[2])
            status = row[3]
            if status == "Unmarked":
                self.sel_status.set("Present") # Default suggestion
            else:
                self.sel_status.set(status)

    def clear_selection(self):
        self.sel_student_id.set("")
        self.sel_student_name.set("")
        self.sel_status.set("")

    def save_single_attendance(self):
        sid = self.sel_student_id.get()
        status = self.sel_status.get()
        d = self.date_var.get()

        if not sid or not status:
            messagebox.showerror("Error", "Please select a student and status.")
            return

        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            # Check if attendance exists
            cursor.execute("SELECT attendance_id FROM attendance WHERE student_id=? AND date=?", (sid, d))
            record = cursor.fetchone()

            if record:
                # Update
                cursor.execute("UPDATE attendance SET status=? WHERE attendance_id=?", (status, record[0]))
            else:
                # Insert
                cursor.execute("INSERT INTO attendance (student_id, date, status) VALUES (?, ?, ?)", (sid, d, status))
            
            conn.commit()
            
            # Refresh treeview seamlessly
            self.fetch_students()
            
        except Exception as e:
            messagebox.showerror("Error", f"Error saving attendance: {e}")
        finally:
            conn.close()

    def mark_all_present(self):
        d = self.date_var.get()
        
        # Get all currently displayed items that are "Unmarked"
        items = self.student_table.get_children()
        unmarked_students = []
        for item in items:
            row = self.student_table.item(item)['values']
            if row[3] == "Unmarked":
                unmarked_students.append(row[0]) # student_id
        
        if not unmarked_students:
            messagebox.showinfo("Info", "No unmarked students to process.")
            return
            
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            for sid in unmarked_students:
                cursor.execute("INSERT INTO attendance (student_id, date, status) VALUES (?, ?, ?)", (sid, d, "Present"))
            conn.commit()
            self.fetch_students()
            messagebox.showinfo("Success", f"{len(unmarked_students)} students marked as Present.")
        except Exception as e:
            messagebox.showerror("Error", f"Error saving bulk attendance: {e}")
        finally:
            conn.close()

if __name__ == "__main__":
    root = tk.Tk()
    app = AttendanceWindow(root)
    root.mainloop()
