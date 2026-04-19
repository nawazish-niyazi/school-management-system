import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import database

class ResultWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Manage Results")
        self.root.geometry("1050x550")

        bg_col = "#f5f5f5"
        self.root.config(bg=bg_col)

        tk.Label(self.root, text="Result Management & Percentage", font=("Arial", 18, "bold"), bg="#0078d7", fg="white").pack(fill=tk.X)

        main_frame = tk.Frame(self.root, bg=bg_col)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Form Frame
        form_frame = tk.Frame(main_frame, bg="white", bd=1, relief=tk.SOLID)
        form_frame.place(x=0, y=0, width=340, height=450)

        tk.Label(form_frame, text="Result Details", font=("Arial", 14, "bold"), bg="white").grid(row=0, columnspan=2, pady=10)

        self.res_id_var = tk.StringVar()
        self.internal_student_id = None
        self.roll_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.exam_type_var = tk.StringVar()
        self.subject_var = tk.StringVar()
        self.marks_var = tk.StringVar()
        self.total_marks_var = tk.StringVar()

        lbl_font = ("Arial", 10)
        ent_font = ("Arial", 10)
        pady_val = 10

        # Roll No & Fetch
        tk.Label(form_frame, text="Roll No:", font=lbl_font, bg="white").grid(row=1, column=0, pady=pady_val, padx=10, sticky="w")
        roll_frame = tk.Frame(form_frame, bg="white")
        roll_frame.grid(row=1, column=1, pady=pady_val, padx=10, sticky="w")
        tk.Entry(roll_frame, textvariable=self.roll_var, font=ent_font, width=10, borderwidth=1, relief="solid").pack(side=tk.LEFT)
        tk.Button(roll_frame, text="Fetch", font=("Arial", 8), bg="#e0e0e0", fg="black", command=self.fetch_student, relief="groove").pack(side=tk.LEFT, padx=5)

        tk.Label(form_frame, text="Student Name:", font=lbl_font, bg="white").grid(row=2, column=0, pady=pady_val, padx=10, sticky="w")
        tk.Entry(form_frame, textvariable=self.name_var, state="readonly", font=ent_font, width=18, borderwidth=1, relief="solid").grid(row=2, column=1, pady=pady_val, padx=10)

        tk.Label(form_frame, text="Exam Type:", font=lbl_font, bg="white").grid(row=3, column=0, pady=pady_val, padx=10, sticky="w")
        cb_exam = ttk.Combobox(form_frame, textvariable=self.exam_type_var, font=ent_font, width=16, state="normal")
        cb_exam['values'] = ("Unit Test", "Mid-Term", "Final Exam")
        cb_exam.grid(row=3, column=1, pady=pady_val, padx=10)

        tk.Label(form_frame, text="Subject:", font=lbl_font, bg="white").grid(row=4, column=0, pady=pady_val, padx=10, sticky="w")
        self.combo_subject = ttk.Combobox(form_frame, textvariable=self.subject_var, font=ent_font, width=16, state="normal")
        self.combo_subject.grid(row=4, column=1, pady=pady_val, padx=10)

        tk.Label(form_frame, text="Marks Obtained:", font=lbl_font, bg="white").grid(row=5, column=0, pady=pady_val, padx=10, sticky="w")
        tk.Entry(form_frame, textvariable=self.marks_var, font=ent_font, width=18, borderwidth=1, relief="solid").grid(row=5, column=1, pady=pady_val, padx=10)

        tk.Label(form_frame, text="Total Marks:", font=lbl_font, bg="white").grid(row=6, column=0, pady=pady_val, padx=10, sticky="w")
        tk.Entry(form_frame, textvariable=self.total_marks_var, font=ent_font, width=18, borderwidth=1, relief="solid").grid(row=6, column=1, pady=pady_val, padx=10)

        # Buttons
        btn_frame = tk.Frame(form_frame, bg="white")
        btn_frame.place(x=10, y=390, width=320)

        btn_font_s = ("Arial", 10)
        btn_bg = "#e0e0e0"

        tk.Button(btn_frame, text="Add", width=7, bg=btn_bg, fg="black", font=btn_font_s, command=self.add_result, relief="groove").grid(row=0, column=0, padx=4)
        tk.Button(btn_frame, text="Update", width=7, bg=btn_bg, fg="black", font=btn_font_s, command=self.update_result, relief="groove").grid(row=0, column=1, padx=4)
        tk.Button(btn_frame, text="Delete", width=7, bg="#f5cfcf", fg="black", font=btn_font_s, command=self.delete_result, relief="groove").grid(row=0, column=2, padx=4)
        tk.Button(btn_frame, text="Clear", width=7, bg=btn_bg, fg="black", font=btn_font_s, command=self.clear_fields, relief="groove").grid(row=0, column=3, padx=4)

        # Table Frame
        table_frame = tk.Frame(main_frame, bd=1, relief=tk.SOLID, bg="white")
        table_frame.place(x=360, y=0, width=650, height=450)

        # Search Bar
        search_frame = tk.Frame(table_frame, bg="white")
        search_frame.pack(fill=tk.X, pady=10, padx=10)
        tk.Label(search_frame, text="Search Roll No:", font=("Arial", 10), bg="white").pack(side=tk.LEFT, padx=5)
        self.search_var = tk.StringVar()
        tk.Entry(search_frame, textvariable=self.search_var, font=ent_font, borderwidth=1, relief="solid").pack(side=tk.LEFT, padx=5)
        tk.Button(search_frame, text="Search", bg=btn_bg, fg="black", font=btn_font_s, command=self.search_data, relief="groove").pack(side=tk.LEFT, padx=5)
        tk.Button(search_frame, text="Show All", bg=btn_bg, fg="black", font=btn_font_s, command=self.fetch_data, relief="groove").pack(side=tk.LEFT, padx=5)

        # TV
        tv_frame = tk.Frame(table_frame, bg="white")
        tv_frame.pack(fill=tk.BOTH, expand=True)

        scroll_y = ttk.Scrollbar(tv_frame, orient=tk.VERTICAL)
        scroll_x = ttk.Scrollbar(tv_frame, orient=tk.HORIZONTAL)
        
        self.res_table = ttk.Treeview(tv_frame, columns=("id", "roll", "name", "subject", "exam_type", "marks", "total", "percentage"), yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
        
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        scroll_y.config(command=self.res_table.yview)
        scroll_x.config(command=self.res_table.xview)

        self.res_table.heading("id", text="Result ID")
        self.res_table.heading("roll", text="Roll No")
        self.res_table.heading("name", text="Name")
        self.res_table.heading("subject", text="Subject")
        self.res_table.heading("exam_type", text="Exam Type")
        self.res_table.heading("marks", text="Marks")
        self.res_table.heading("total", text="Total")
        self.res_table.heading("percentage", text="%")
        
        self.res_table['show'] = 'headings'
        self.res_table.column("id", width=60)
        self.res_table.column("roll", width=60)
        self.res_table.column("name", width=120)
        self.res_table.column("exam_type", width=90)
        self.res_table.column("marks", width=60)
        self.res_table.column("total", width=60)
        self.res_table.column("percentage", width=60)
        
        self.res_table.pack(fill=tk.BOTH, expand=True)
        self.res_table.bind("<ButtonRelease-1>", self.get_cursor)

        self.populate_subjects()
        self.fetch_data()

    def populate_subjects(self):
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT DISTINCT subject_name FROM subjects")
            subs = [row[0] for row in cursor.fetchall() if row[0]]
            self.combo_subject['values'] = subs
        except:
            pass
        finally:
            if conn: conn.close()

    def fetch_student(self):
        roll = self.roll_var.get()
        if not roll:
            messagebox.showerror("Error", "Please enter Roll No first")
            return
            
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT student_id, name FROM students WHERE roll_no=?", (roll,))
            row = cursor.fetchone()
            if row:
                self.internal_student_id = row[0]
                self.name_var.set(row[1])
            else:
                self.internal_student_id = None
                self.name_var.set("")
                messagebox.showerror("Error", "No student found with this Roll No!")
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            conn.close()

    def add_result(self):
        if not self.internal_student_id:
            messagebox.showerror("Error", "Please fetch a valid student first")
            return
            
        if self.subject_var.get() == "" or self.marks_var.get() == "" or self.total_marks_var.get() == "" or self.exam_type_var.get() == "":
            messagebox.showerror("Error", "All fields are required")
            return
        
        try:
            m = int(self.marks_var.get())
            tm = int(self.total_marks_var.get())
            if tm == 0:
                messagebox.showerror("Error", "Total marks cannot be zero")
                return
        except ValueError:
            messagebox.showerror("Error", "Marks must be integers")
            return
            
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            query = "INSERT INTO results (student_id, subject, marks, total_marks, exam_type) VALUES (?, ?, ?, ?, ?)"
            cursor.execute(query, (self.internal_student_id, self.subject_var.get(), m, tm, self.exam_type_var.get()))
            conn.commit()
            self.fetch_data()
            self.clear_fields()
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            conn.close()

    def fetch_data(self):
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            query = """
                SELECT r.result_id, s.roll_no, s.name, r.subject, r.exam_type, r.marks, r.total_marks, s.student_id
                FROM results r
                JOIN students s ON r.student_id = s.student_id
            """
            cursor.execute(query)
            rows = cursor.fetchall()
            self.res_table.delete(*self.res_table.get_children())
            for row in rows:
                m = row[5]
                tm = row[6]
                percent = round((m / tm) * 100, 2) if tm > 0 else 0
                r = list(row[:7])  # up to total_marks
                r.append(f"{percent}%")
                # Store student_id temporarily or rely strictly on roll mapping
                # The data we visually put inside the treeview: ID, Roll, Name, Sub, Exam, Marks, Total, %
                self.res_table.insert('', tk.END, values=r)
            conn.commit()
        except Exception as e:
            pass
        finally:
            conn.close()

    def search_data(self):
        search_val = self.search_var.get()
        if not search_val:
            self.fetch_data()
            return
            
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            query = """
                SELECT r.result_id, s.roll_no, s.name, r.subject, r.exam_type, r.marks, r.total_marks
                FROM results r
                JOIN students s ON r.student_id = s.student_id
                WHERE s.roll_no = ?
            """
            cursor.execute(query, (search_val,))
            rows = cursor.fetchall()
            self.res_table.delete(*self.res_table.get_children())
            for row in rows:
                m = row[5]
                tm = row[6]
                percent = round((m / tm) * 100, 2) if tm > 0 else 0
                r = list(row[:7])
                r.append(f"{percent}%")
                self.res_table.insert('', tk.END, values=r)
            conn.commit()
        except:
            pass
        finally:
            conn.close()

    def clear_fields(self):
        self.res_id_var.set("")
        self.internal_student_id = None
        self.roll_var.set("")
        self.name_var.set("")
        self.subject_var.set("")
        self.exam_type_var.set("")
        self.marks_var.set("")
        self.total_marks_var.set("")

    def get_cursor(self, ev):
        cursor_row = self.res_table.focus()
        contents = self.res_table.item(cursor_row)
        row = contents['values']
        if row:
            self.res_id_var.set(row[0])
            self.roll_var.set(row[1])
            self.name_var.set(row[2])
            self.subject_var.set(row[3])
            
            # Since exam_type is new, handle None safely
            exam = row[4]
            self.exam_type_var.set(exam if exam and exam != 'None' else "")
            
            self.marks_var.set(row[5])
            self.total_marks_var.set(row[6])
            
            self.fetch_student()  # Sets the internal_student_id by fetching the roll again implicitly

    def update_result(self):
        if self.res_id_var.get() == "":
            messagebox.showerror("Error", "Please select a result from the table first!")
            return
            
        if not self.internal_student_id:
            messagebox.showerror("Error", "Please secure a valid student Roll No/Data")
            return
            
        try:
            m = int(self.marks_var.get())
            tm = int(self.total_marks_var.get())
        except ValueError:
            messagebox.showerror("Error", "Marks must be integers")
            return
            
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            query = "UPDATE results SET student_id=?, subject=?, marks=?, total_marks=?, exam_type=? WHERE result_id=?"
            cursor.execute(query, (self.internal_student_id, self.subject_var.get(), m, tm, self.exam_type_var.get(), self.res_id_var.get()))
            conn.commit()
            self.fetch_data()
            self.clear_fields()
        except:
            pass
        finally:
            conn.close()

    def delete_result(self):
        if self.res_id_var.get() == "":
            return
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM results WHERE result_id=?", (self.res_id_var.get(),))
            conn.commit()
            self.fetch_data()
            self.clear_fields()
        except:
            pass
        finally:
            conn.close()

if __name__ == "__main__":
    root = tk.Tk()
    app = ResultWindow(root)
    root.mainloop()
