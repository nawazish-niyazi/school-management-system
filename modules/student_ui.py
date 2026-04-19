import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import database

class StudentWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Manage Students")
        self.root.geometry("1000x600")
        
        bg_col = "#f5f5f5"
        self.root.config(bg=bg_col)

        # Title
        tk.Label(self.root, text="Student Management", font=("Arial", 18, "bold"), bg="#0078d7", fg="white").pack(fill=tk.X)

        # Main Frame
        main_frame = tk.Frame(self.root, bg=bg_col)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Form Frame
        form_frame = tk.Frame(main_frame, bg="white", bd=1, relief=tk.SOLID)
        form_frame.place(x=0, y=0, width=350, height=500)

        tk.Label(form_frame, text="Student Details", font=("Arial", 14, "bold"), bg="white").grid(row=0, columnspan=2, pady=10)

        # Labels and Entries
        self.std_id_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.roll_var = tk.StringVar()
        self.class_var = tk.StringVar()
        self.section_var = tk.StringVar()
        self.gender_var = tk.StringVar()
        self.dob_var = tk.StringVar()
        self.phone_var = tk.StringVar()

        lbl_font = ("Arial", 10)
        ent_font = ("Arial", 10)
        pady_val = 5

        tk.Label(form_frame, text="Name:", font=lbl_font, bg="white").grid(row=1, column=0, pady=pady_val, padx=10, sticky="w")
        self.ent_name = tk.Entry(form_frame, textvariable=self.name_var, font=ent_font, width=20, borderwidth=1, relief="solid")
        self.ent_name.grid(row=1, column=1, pady=pady_val, padx=10)

        tk.Label(form_frame, text="Roll No:", font=lbl_font, bg="white").grid(row=2, column=0, pady=pady_val, padx=10, sticky="w")
        tk.Entry(form_frame, textvariable=self.roll_var, font=ent_font, width=20, borderwidth=1, relief="solid").grid(row=2, column=1, pady=pady_val, padx=10)

        tk.Label(form_frame, text="Class:", font=lbl_font, bg="white").grid(row=3, column=0, pady=pady_val, padx=10, sticky="w")
        tk.Entry(form_frame, textvariable=self.class_var, font=ent_font, width=20, borderwidth=1, relief="solid").grid(row=3, column=1, pady=pady_val, padx=10)

        tk.Label(form_frame, text="Section:", font=lbl_font, bg="white").grid(row=4, column=0, pady=pady_val, padx=10, sticky="w")
        tk.Entry(form_frame, textvariable=self.section_var, font=ent_font, width=20, borderwidth=1, relief="solid").grid(row=4, column=1, pady=pady_val, padx=10)

        tk.Label(form_frame, text="Gender:", font=lbl_font, bg="white").grid(row=5, column=0, pady=pady_val, padx=10, sticky="w")
        cb_gender = ttk.Combobox(form_frame, textvariable=self.gender_var, font=ent_font, width=18, state="readonly")
        cb_gender['values'] = ("Male", "Female", "Other")
        cb_gender.grid(row=5, column=1, pady=pady_val, padx=10)

        tk.Label(form_frame, text="DOB (YYYY-MM-DD):", font=lbl_font, bg="white").grid(row=6, column=0, pady=pady_val, padx=10, sticky="w")
        tk.Entry(form_frame, textvariable=self.dob_var, font=ent_font, width=20, borderwidth=1, relief="solid").grid(row=6, column=1, pady=pady_val, padx=10)

        tk.Label(form_frame, text="Phone:", font=lbl_font, bg="white").grid(row=7, column=0, pady=pady_val, padx=10, sticky="w")
        tk.Entry(form_frame, textvariable=self.phone_var, font=ent_font, width=20, borderwidth=1, relief="solid").grid(row=7, column=1, pady=pady_val, padx=10)

        tk.Label(form_frame, text="Address:", font=lbl_font, bg="white").grid(row=8, column=0, pady=pady_val, padx=10, sticky="w")
        self.txt_address = tk.Text(form_frame, font=ent_font, width=20, height=3, borderwidth=1, relief="solid")
        self.txt_address.grid(row=8, column=1, pady=pady_val, padx=10)

        # Buttons Frame
        btn_frame = tk.Frame(form_frame, bg="white")
        btn_frame.place(x=10, y=420, width=330)

        btn_font_s = ("Arial", 10)
        btn_bg = "#e0e0e0"

        btn_add = tk.Button(btn_frame, text="Add", width=8, bg=btn_bg, fg="black", font=btn_font_s, command=self.add_student, relief="groove")
        btn_add.grid(row=0, column=0, padx=4)

        btn_update = tk.Button(btn_frame, text="Update", width=8, bg=btn_bg, fg="black", font=btn_font_s, command=self.update_student, relief="groove")
        btn_update.grid(row=0, column=1, padx=4)

        btn_delete = tk.Button(btn_frame, text="Delete", width=8, bg="#f5cfcf", fg="black", font=btn_font_s, command=self.delete_student, relief="groove")
        btn_delete.grid(row=0, column=2, padx=4)

        btn_clear = tk.Button(btn_frame, text="Clear", width=8, bg=btn_bg, fg="black", font=btn_font_s, command=self.clear_fields, relief="groove")
        btn_clear.grid(row=0, column=3, padx=4)

        # Table Frame
        table_frame = tk.Frame(main_frame, bd=1, relief=tk.SOLID, bg="white")
        table_frame.place(x=360, y=0, width=580, height=500)

        # Search Bar
        search_frame = tk.Frame(table_frame, bg="white")
        search_frame.pack(fill=tk.X, pady=10, padx=10)

        tk.Label(search_frame, text="Search Roll No:", font=("Arial", 10), bg="white").pack(side=tk.LEFT, padx=5)
        self.search_var = tk.StringVar()
        tk.Entry(search_frame, textvariable=self.search_var, font=ent_font, borderwidth=1, relief="solid").pack(side=tk.LEFT, padx=5)
        tk.Button(search_frame, text="Search", bg=btn_bg, fg="black", font=btn_font_s, command=self.search_data, relief="groove").pack(side=tk.LEFT, padx=5)
        tk.Button(search_frame, text="Show All", bg=btn_bg, fg="black", font=btn_font_s, command=self.fetch_data, relief="groove").pack(side=tk.LEFT, padx=5)

        # TV
        tv_frame = tk.Frame(table_frame)
        tv_frame.pack(fill=tk.BOTH, expand=True)

        scroll_x = ttk.Scrollbar(tv_frame, orient=tk.HORIZONTAL)
        scroll_y = ttk.Scrollbar(tv_frame, orient=tk.VERTICAL)

        self.student_table = ttk.Treeview(tv_frame, columns=("id", "name", "roll", "class", "section", "gender", "dob", "phone", "address"), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        self.student_table.heading("id", text="ID")
        self.student_table.heading("name", text="Name")
        self.student_table.heading("roll", text="Roll No")
        self.student_table.heading("class", text="Class")
        self.student_table.heading("section", text="Section")
        self.student_table.heading("gender", text="Gender")
        self.student_table.heading("dob", text="DOB")
        self.student_table.heading("phone", text="Phone")
        self.student_table.heading("address", text="Address")
        
        self.student_table['show'] = 'headings'
        self.student_table.column("id", width=30)
        self.student_table.column("name", width=120)
        self.student_table.column("roll", width=80)
        self.student_table.column("class", width=80)
        
        self.student_table.pack(fill=tk.BOTH, expand=True)
        self.student_table.bind("<ButtonRelease-1>", self.get_cursor)

        self.fetch_data()

    def add_student(self):
        if self.name_var.get() == "" or self.roll_var.get() == "":
            messagebox.showerror("Error", "All fields are required!")
            return
        
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            query = "INSERT INTO students (name, roll_no, class, section, gender, dob, phone, address) VALUES (?, ?, ?, ?, ?, ?, ?, ?)"
            values = (self.name_var.get(), self.roll_var.get(), self.class_var.get(),
                      self.section_var.get(), self.gender_var.get(), self.dob_var.get(),
                      self.phone_var.get(), self.txt_address.get('1.0', tk.END).strip())
            cursor.execute(query, values)
            conn.commit()
            self.fetch_data()
            self.clear_fields()
            messagebox.showinfo("Success", "Student Added Successfully")
        except Exception as e:
            messagebox.showerror("Error", f"Error adding student: {e}")
        finally:
            conn.close()

    def fetch_data(self):
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM students")
            rows = cursor.fetchall()
            self.student_table.delete(*self.student_table.get_children())
            if len(rows) != 0:
                for row in rows:
                    self.student_table.insert('', tk.END, values=row)
            conn.commit()
        except:
            pass
        finally:
            conn.close()

    def clear_fields(self):
        self.std_id_var.set("")
        self.name_var.set("")
        self.roll_var.set("")
        self.class_var.set("")
        self.section_var.set("")
        self.gender_var.set("")
        self.dob_var.set("")
        self.phone_var.set("")
        self.txt_address.delete('1.0', tk.END)

    def get_cursor(self, ev):
        cursor_row = self.student_table.focus()
        contents = self.student_table.item(cursor_row)
        row = contents['values']
        
        if row:
            self.std_id_var.set(row[0])
            self.name_var.set(row[1])
            self.roll_var.set(row[2])
            self.class_var.set(row[3])
            self.section_var.set(row[4])
            self.gender_var.set(row[5])
            self.dob_var.set(row[6])
            self.phone_var.set(row[7])
            self.txt_address.delete('1.0', tk.END)
            self.txt_address.insert(tk.END, row[8])

    def update_student(self):
        if self.std_id_var.get() == "":
            messagebox.showerror("Error", "Please select a student to update")
            return
        
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            query = "UPDATE students SET name=?, roll_no=?, class=?, section=?, gender=?, dob=?, phone=?, address=? WHERE student_id=?"
            values = (self.name_var.get(), self.roll_var.get(), self.class_var.get(),
                      self.section_var.get(), self.gender_var.get(), self.dob_var.get(),
                      self.phone_var.get(), self.txt_address.get('1.0', tk.END).strip(), self.std_id_var.get())
            cursor.execute(query, values)
            conn.commit()
            self.fetch_data()
            self.clear_fields()
            messagebox.showinfo("Success", "Student Updated Successfully")
        except Exception as e:
            messagebox.showerror("Error", f"Error updating student: {e}")
        finally:
            conn.close()

    def delete_student(self):
        if self.std_id_var.get() == "":
            messagebox.showerror("Error", "Please select a student to delete")
            return
        
        confirm = messagebox.askyesno("Confirm", "Are you sure you want to delete?")
        if confirm:
            conn = database.get_connection()
            try:
                cursor = conn.cursor()
                cursor.execute("DELETE FROM students WHERE student_id=?", (self.std_id_var.get(),))
                conn.commit()
                self.fetch_data()
                self.clear_fields()
                messagebox.showinfo("Success", "Student Deleted Successfully")
            except Exception as e:
                messagebox.showerror("Error", f"Error deleting student: {e}")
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
            cursor.execute("SELECT * FROM students WHERE roll_no LIKE ?", ('%'+search_val+'%',))
            rows = cursor.fetchall()
            self.student_table.delete(*self.student_table.get_children())
            for row in rows:
                self.student_table.insert('', tk.END, values=row)
            conn.commit()
        except:
            pass
        finally:
            conn.close()

if __name__ == "__main__":
    root = tk.Tk()
    app = StudentWindow(root)
    root.mainloop()
