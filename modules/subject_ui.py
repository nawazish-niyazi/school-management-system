import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import database

class SubjectWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Manage Subjects")
        self.root.geometry("800x400")
        
        bg_col = "#f5f5f5"
        self.root.config(bg=bg_col)

        tk.Label(self.root, text="Subject Management", font=("Arial", 18, "bold"), bg="#0078d7", fg="white").pack(fill=tk.X)

        main_frame = tk.Frame(self.root, bg=bg_col)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Form Frame
        form_frame = tk.Frame(main_frame, bg="white", bd=1, relief=tk.SOLID)
        form_frame.place(x=0, y=0, width=320, height=330)

        tk.Label(form_frame, text="Subject Details", font=("Arial", 14, "bold"), bg="white").grid(row=0, columnspan=2, pady=10)

        self.sub_id_var = tk.StringVar()
        self.sub_name_var = tk.StringVar()
        self.class_var = tk.StringVar()
        self.teacher_var = tk.StringVar()

        lbl_font = ("Arial", 10)
        ent_font = ("Arial", 10)
        pady_val = 15

        tk.Label(form_frame, text="Subject:", font=lbl_font, bg="white").grid(row=1, column=0, pady=pady_val, padx=10, sticky="w")
        tk.Entry(form_frame, textvariable=self.sub_name_var, font=ent_font, width=15, borderwidth=1, relief="solid").grid(row=1, column=1, pady=pady_val, padx=10)

        tk.Label(form_frame, text="Class:", font=lbl_font, bg="white").grid(row=2, column=0, pady=pady_val, padx=10, sticky="w")
        tk.Entry(form_frame, textvariable=self.class_var, font=ent_font, width=15, borderwidth=1, relief="solid").grid(row=2, column=1, pady=pady_val, padx=10)

        tk.Label(form_frame, text="Assign Teacher:", font=lbl_font, bg="white").grid(row=3, column=0, pady=pady_val, padx=10, sticky="w")
        self.combo_teacher = ttk.Combobox(form_frame, textvariable=self.teacher_var, font=ent_font, width=13, state="readonly")
        self.combo_teacher.grid(row=3, column=1, pady=pady_val, padx=10)

        # Buttons
        btn_frame = tk.Frame(form_frame, bg="white")
        btn_frame.place(x=10, y=250, width=300)

        btn_font_s = ("Arial", 10)
        btn_bg = "#e0e0e0"

        tk.Button(btn_frame, text="Add", width=6, bg=btn_bg, fg="black", command=self.add_sub, relief="groove").grid(row=0, column=0, padx=2)
        tk.Button(btn_frame, text="Update", width=6, bg=btn_bg, fg="black", command=self.update_sub, relief="groove").grid(row=0, column=1, padx=2)
        tk.Button(btn_frame, text="Delete", width=6, bg="#f5cfcf", fg="black", command=self.delete_sub, relief="groove").grid(row=0, column=2, padx=2)
        tk.Button(btn_frame, text="Clear", width=6, bg=btn_bg, fg="black", command=self.clear_fields, relief="groove").grid(row=0, column=3, padx=2)

        # Table Frame
        table_frame = tk.Frame(main_frame, bd=1, relief=tk.SOLID, bg="white")
        table_frame.place(x=340, y=0, width=420, height=330)

        scroll_y = ttk.Scrollbar(table_frame, orient=tk.VERTICAL)
        self.sub_table = ttk.Treeview(table_frame, columns=("id", "subject", "class", "teacher"), yscrollcommand=scroll_y.set)
        
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_y.config(command=self.sub_table.yview)

        self.sub_table.heading("id", text="ID")
        self.sub_table.heading("subject", text="Subject")
        self.sub_table.heading("class", text="Class")
        self.sub_table.heading("teacher", text="Teacher Assigned")
        
        self.sub_table['show'] = 'headings'
        self.sub_table.column("id", width=30)
        self.sub_table.column("class", width=50)
        
        self.sub_table.pack(fill=tk.BOTH, expand=True)
        self.sub_table.bind("<ButtonRelease-1>", self.get_cursor)

        self.fetch_teachers()
        self.fetch_data()

    def fetch_teachers(self):
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT name, subject FROM teachers ORDER BY name")
            rows = cursor.fetchall()
            teachers = [f"{r[0]} ({r[1]})" for r in rows]
            self.combo_teacher['values'] = teachers
        except:
            pass
        finally:
            if conn: conn.close()

    def add_sub(self):
        if self.sub_name_var.get() == "":
            messagebox.showerror("Error", "Subject Name required")
            return
        
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            query = "INSERT INTO subjects (subject_name, class, teacher_name) VALUES (?, ?, ?)"
            cursor.execute(query, (self.sub_name_var.get(), self.class_var.get(), self.teacher_var.get()))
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
            cursor.execute("SELECT * FROM subjects")
            rows = cursor.fetchall()
            self.sub_table.delete(*self.sub_table.get_children())
            for row in rows:
                self.sub_table.insert('', tk.END, values=row)
            conn.commit()
        except:
            pass
        finally:
            conn.close()

    def clear_fields(self):
        self.sub_id_var.set("")
        self.sub_name_var.set("")
        self.class_var.set("")
        self.teacher_var.set("")

    def get_cursor(self, ev):
        cursor_row = self.sub_table.focus()
        contents = self.sub_table.item(cursor_row)
        row = contents['values']
        if row:
            self.sub_id_var.set(row[0])
            self.sub_name_var.set(row[1])
            self.class_var.set(row[2])
            if len(row) > 3:
                self.teacher_var.set(row[3])
            else:
                self.teacher_var.set("")

    def update_sub(self):
        if self.sub_id_var.get() == "":
            return
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            query = "UPDATE subjects SET subject_name=?, class=?, teacher_name=? WHERE subject_id=?"
            cursor.execute(query, (self.sub_name_var.get(), self.class_var.get(), self.teacher_var.get(), self.sub_id_var.get()))
            conn.commit()
            self.fetch_data()
            self.clear_fields()
        except:
            pass
        finally:
            conn.close()

    def delete_sub(self):
        if self.sub_id_var.get() == "":
            return
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM subjects WHERE subject_id=?", (self.sub_id_var.get(),))
            conn.commit()
            self.fetch_data()
            self.clear_fields()
        except:
            pass
        finally:
            conn.close()

if __name__ == "__main__":
    root = tk.Tk()
    app = SubjectWindow(root)
    root.mainloop()
