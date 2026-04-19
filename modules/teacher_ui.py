import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import database

class TeacherWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Manage Teachers")
        self.root.geometry("900x500")
        
        bg_col = "#f5f5f5"
        self.root.config(bg=bg_col)

        # Title
        tk.Label(self.root, text="Teacher Management", font=("Arial", 18, "bold"), bg="#0078d7", fg="white").pack(fill=tk.X)

        main_frame = tk.Frame(self.root, bg=bg_col)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Form Frame
        form_frame = tk.Frame(main_frame, bg="white", bd=1, relief=tk.SOLID)
        form_frame.place(x=0, y=0, width=320, height=400)

        tk.Label(form_frame, text="Teacher Details", font=("Arial", 14, "bold"), bg="white").grid(row=0, columnspan=2, pady=10)

        self.t_id_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.subject_var = tk.StringVar()
        self.phone_var = tk.StringVar()
        self.email_var = tk.StringVar()

        lbl_font = ("Arial", 10)
        ent_font = ("Arial", 10)
        pady_val = 10

        tk.Label(form_frame, text="Name:", font=lbl_font, bg="white").grid(row=1, column=0, pady=pady_val, padx=10, sticky="w")
        tk.Entry(form_frame, textvariable=self.name_var, font=ent_font, width=20, borderwidth=1, relief="solid").grid(row=1, column=1, pady=pady_val, padx=10)

        tk.Label(form_frame, text="Subject:", font=lbl_font, bg="white").grid(row=2, column=0, pady=pady_val, padx=10, sticky="w")
        tk.Entry(form_frame, textvariable=self.subject_var, font=ent_font, width=20, borderwidth=1, relief="solid").grid(row=2, column=1, pady=pady_val, padx=10)

        tk.Label(form_frame, text="Phone:", font=lbl_font, bg="white").grid(row=3, column=0, pady=pady_val, padx=10, sticky="w")
        tk.Entry(form_frame, textvariable=self.phone_var, font=ent_font, width=20, borderwidth=1, relief="solid").grid(row=3, column=1, pady=pady_val, padx=10)

        tk.Label(form_frame, text="Email:", font=lbl_font, bg="white").grid(row=4, column=0, pady=pady_val, padx=10, sticky="w")
        tk.Entry(form_frame, textvariable=self.email_var, font=ent_font, width=20, borderwidth=1, relief="solid").grid(row=4, column=1, pady=pady_val, padx=10)

        # Buttons Frame
        btn_frame = tk.Frame(form_frame, bg="white")
        btn_frame.place(x=10, y=300, width=300)

        btn_font_s = ("Arial", 10)
        btn_bg = "#e0e0e0"

        tk.Button(btn_frame, text="Add", width=7, bg=btn_bg, fg="black", font=btn_font_s, command=self.add_teacher, relief="groove").grid(row=0, column=0, padx=3)
        tk.Button(btn_frame, text="Update", width=7, bg=btn_bg, fg="black", font=btn_font_s, command=self.update_teacher, relief="groove").grid(row=0, column=1, padx=3)
        tk.Button(btn_frame, text="Delete", width=7, bg="#f5cfcf", fg="black", font=btn_font_s, command=self.delete_teacher, relief="groove").grid(row=0, column=2, padx=3)
        tk.Button(btn_frame, text="Clear", width=7, bg=btn_bg, fg="black", font=btn_font_s, command=self.clear_fields, relief="groove").grid(row=0, column=3, padx=3)

        # Table Frame
        table_frame = tk.Frame(main_frame, bd=1, relief=tk.SOLID, bg="white")
        table_frame.place(x=340, y=0, width=500, height=400)

        scroll_y = ttk.Scrollbar(table_frame, orient=tk.VERTICAL)
        self.teacher_table = ttk.Treeview(table_frame, columns=("id", "name", "subject", "phone", "email"), yscrollcommand=scroll_y.set)
        
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_y.config(command=self.teacher_table.yview)

        self.teacher_table.heading("id", text="ID")
        self.teacher_table.heading("name", text="Name")
        self.teacher_table.heading("subject", text="Subject")
        self.teacher_table.heading("phone", text="Phone")
        self.teacher_table.heading("email", text="Email")
        
        self.teacher_table['show'] = 'headings'
        self.teacher_table.column("id", width=30)
        
        self.teacher_table.pack(fill=tk.BOTH, expand=True)
        self.teacher_table.bind("<ButtonRelease-1>", self.get_cursor)

        self.fetch_data()

    def add_teacher(self):
        if self.name_var.get() == "":
            messagebox.showerror("Error", "Name is required!")
            return
        
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            query = "INSERT INTO teachers (name, subject, phone, email) VALUES (?, ?, ?, ?)"
            values = (self.name_var.get(), self.subject_var.get(), self.phone_var.get(), self.email_var.get())
            cursor.execute(query, values)
            conn.commit()
            self.fetch_data()
            self.clear_fields()
            messagebox.showinfo("Success", "Teacher Added Successfully")
        except Exception as e:
            messagebox.showerror("Error", f"Error adding teacher: {e}")
        finally:
            conn.close()

    def fetch_data(self):
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM teachers")
            rows = cursor.fetchall()
            self.teacher_table.delete(*self.teacher_table.get_children())
            for row in rows:
                self.teacher_table.insert('', tk.END, values=row)
            conn.commit()
        except:
            pass
        finally:
            conn.close()

    def clear_fields(self):
        self.t_id_var.set("")
        self.name_var.set("")
        self.subject_var.set("")
        self.phone_var.set("")
        self.email_var.set("")

    def get_cursor(self, ev):
        cursor_row = self.teacher_table.focus()
        contents = self.teacher_table.item(cursor_row)
        row = contents['values']
        if row:
            self.t_id_var.set(row[0])
            self.name_var.set(row[1])
            self.subject_var.set(row[2])
            self.phone_var.set(row[3])
            self.email_var.set(row[4])

    def update_teacher(self):
        if self.t_id_var.get() == "":
            messagebox.showerror("Error", "Select a teacher first!")
            return
        
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            query = "UPDATE teachers SET name=?, subject=?, phone=?, email=? WHERE teacher_id=?"
            values = (self.name_var.get(), self.subject_var.get(), self.phone_var.get(), self.email_var.get(), self.t_id_var.get())
            cursor.execute(query, values)
            conn.commit()
            self.fetch_data()
            self.clear_fields()
            messagebox.showinfo("Success", "Teacher Updated")
        except Exception as e:
            messagebox.showerror("Error", f"Error updating: {e}")
        finally:
            conn.close()

    def delete_teacher(self):
        if self.t_id_var.get() == "":
            messagebox.showerror("Error", "Select a teacher first!")
            return
        
        confirm = messagebox.askyesno("Confirm", "Are you sure?")
        if confirm:
            conn = database.get_connection()
            try:
                cursor = conn.cursor()
                cursor.execute("DELETE FROM teachers WHERE teacher_id=?", (self.t_id_var.get(),))
                conn.commit()
                self.fetch_data()
                self.clear_fields()
                messagebox.showinfo("Success", "Teacher Deleted")
            except Exception as e:
                messagebox.showerror("Error", f"Error deleting: {e}")
            finally:
                conn.close()

if __name__ == "__main__":
    root = tk.Tk()
    app = TeacherWindow(root)
    root.mainloop()
