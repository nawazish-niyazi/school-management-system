import tkinter as tk
from tkinter import messagebox
import database

# Importing all modules (CRUD screens)
from modules.student_ui import StudentWindow
from modules.teacher_ui import TeacherWindow
from modules.subject_ui import SubjectWindow
from modules.fee_ui import FeeWindow
from modules.attendance_ui import AttendanceWindow
from modules.result_ui import ResultWindow

class DashboardWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("School Management System - Dashboard")
        self.root.geometry("800x600")
        self.root.eval('tk::PlaceWindow . center')
        
        bg_col = "#f5f5f5"
        self.root.configure(bg=bg_col)

        # Top Header
        header = tk.Frame(self.root, bg="#0078d7", height=80)
        header.pack(fill=tk.X, side=tk.TOP)
        title_label = tk.Label(header, text="School Management Dashboard", font=("Arial", 22, "bold"), bg="#0078d7", fg="white")
        title_label.pack(pady=20)

        # Main Body Frame
        self.main_frame = tk.Frame(self.root, bg=bg_col)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Summary Frame (Stats)
        self.summary_frame = tk.Frame(self.main_frame, bg=bg_col)
        self.summary_frame.pack(fill=tk.X, pady=10)

        stat_bg = "#e0e0e0"
        stat_fg = "black"

        self.lbl_total_students = tk.Label(self.summary_frame, text="Total Students: 0", font=("Arial", 12), bg=stat_bg, fg=stat_fg, width=20, pady=10, borderwidth=1, relief="solid")
        self.lbl_total_students.grid(row=0, column=0, padx=10)

        self.lbl_total_teachers = tk.Label(self.summary_frame, text="Total Teachers: 0", font=("Arial", 12), bg=stat_bg, fg=stat_fg, width=20, pady=10, borderwidth=1, relief="solid")
        self.lbl_total_teachers.grid(row=0, column=1, padx=10)

        self.lbl_total_fees = tk.Label(self.summary_frame, text="Total Fees: ₹0", font=("Arial", 12), bg=stat_bg, fg=stat_fg, width=20, pady=10, borderwidth=1, relief="solid")
        self.lbl_total_fees.grid(row=0, column=2, padx=10)

        self.refresh_stats()

        # Buttons Frame
        self.btns_frame = tk.Frame(self.main_frame, bg=bg_col)
        self.btns_frame.pack(pady=30)

        btn_font = ("Arial", 11)
        btn_width = 18
        btn_bg = "#ffffff"
        btn_fg = "black"

        btn_student = tk.Button(self.btns_frame, text="Manage Students", font=btn_font, bg=btn_bg, fg=btn_fg, width=btn_width, command=self.open_students, relief="groove")
        btn_student.grid(row=0, column=0, padx=20, pady=15)

        btn_teacher = tk.Button(self.btns_frame, text="Manage Teachers", font=btn_font, bg=btn_bg, fg=btn_fg, width=btn_width, command=self.open_teachers, relief="groove")
        btn_teacher.grid(row=0, column=1, padx=20, pady=15)

        btn_subject = tk.Button(self.btns_frame, text="Manage Subjects", font=btn_font, bg=btn_bg, fg=btn_fg, width=btn_width, command=self.open_subjects, relief="groove")
        btn_subject.grid(row=0, column=2, padx=20, pady=15)

        btn_fee = tk.Button(self.btns_frame, text="Manage Fees", font=btn_font, bg=btn_bg, fg=btn_fg, width=btn_width, command=self.open_fees, relief="groove")
        btn_fee.grid(row=1, column=0, padx=20, pady=15)

        btn_attendance = tk.Button(self.btns_frame, text="Attendance", font=btn_font, bg=btn_bg, fg=btn_fg, width=btn_width, command=self.open_attendance, relief="groove")
        btn_attendance.grid(row=1, column=1, padx=20, pady=15)

        btn_result = tk.Button(self.btns_frame, text="Manage Results", font=btn_font, bg=btn_bg, fg=btn_fg, width=btn_width, command=self.open_results, relief="groove")
        btn_result.grid(row=1, column=2, padx=20, pady=15)

        # Refresh button
        btn_refresh = tk.Button(self.main_frame, text="Refresh Dashboard", font=("Arial", 11), bg="#e0e0e0", fg="black", command=self.refresh_stats, relief="groove")
        btn_refresh.pack(pady=10)

    def refresh_stats(self):
        conn = database.get_connection()
        if not conn:
            return

        try:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM students")
            total_students = cursor.fetchone()[0]
            self.lbl_total_students.config(text=f"Total Students: {total_students}")

            cursor.execute("SELECT COUNT(*) FROM teachers")
            total_teachers = cursor.fetchone()[0]
            self.lbl_total_teachers.config(text=f"Total Teachers: {total_teachers}")

            cursor.execute("SELECT SUM(amount) FROM fees WHERE status='Paid'")
            total_fees = cursor.fetchone()[0]
            if not total_fees:
                total_fees = 0
            self.lbl_total_fees.config(text=f"Total Fees: ₹{total_fees}")
            
        except Exception as e:
            print("Error refreshing stats", e)
        finally:
            if conn:
                conn.close()

    def open_students(self):
        new_win = tk.Toplevel(self.root)
        app = StudentWindow(new_win)

    def open_teachers(self):
        new_win = tk.Toplevel(self.root)
        app = TeacherWindow(new_win)

    def open_subjects(self):
        new_win = tk.Toplevel(self.root)
        app = SubjectWindow(new_win)

    def open_fees(self):
        new_win = tk.Toplevel(self.root)
        app = FeeWindow(new_win)

    def open_attendance(self):
        new_win = tk.Toplevel(self.root)
        app = AttendanceWindow(new_win)

    def open_results(self):
        new_win = tk.Toplevel(self.root)
        app = ResultWindow(new_win)

if __name__ == "__main__":
    root = tk.Tk()
    app = DashboardWindow(root)
    root.mainloop()
