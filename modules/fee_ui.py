import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import database

class FeeWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Manage Fees")
        self.root.geometry("900x500")

        bg_col = "#f5f5f5"
        self.root.config(bg=bg_col)

        tk.Label(self.root, text="Fee Management", font=("Arial", 18, "bold"), bg="#0078d7", fg="white").pack(fill=tk.X)

        main_frame = tk.Frame(self.root, bg=bg_col)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Form Frame
        form_frame = tk.Frame(main_frame, bg="white", bd=1, relief=tk.SOLID)
        form_frame.place(x=0, y=0, width=320, height=400)

        tk.Label(form_frame, text="Fee Details", font=("Arial", 14, "bold"), bg="white").grid(row=0, columnspan=2, pady=10)

        self.fee_id_var = tk.StringVar()
        self.student_id_var = tk.StringVar()
        self.amount_var = tk.StringVar()
        self.status_var = tk.StringVar()
        self.payment_date_var = tk.StringVar()

        lbl_font = ("Arial", 10)
        ent_font = ("Arial", 10)
        pady_val = 15

        tk.Label(form_frame, text="Student ID:", font=lbl_font, bg="white").grid(row=1, column=0, pady=pady_val, padx=10, sticky="w")
        tk.Entry(form_frame, textvariable=self.student_id_var, font=ent_font, width=15, borderwidth=1, relief="solid").grid(row=1, column=1, pady=pady_val, padx=10)

        tk.Label(form_frame, text="Amount:", font=lbl_font, bg="white").grid(row=2, column=0, pady=pady_val, padx=10, sticky="w")
        tk.Entry(form_frame, textvariable=self.amount_var, font=ent_font, width=15, borderwidth=1, relief="solid").grid(row=2, column=1, pady=pady_val, padx=10)

        tk.Label(form_frame, text="Status:", font=lbl_font, bg="white").grid(row=3, column=0, pady=pady_val, padx=10, sticky="w")
        cb_status = ttk.Combobox(form_frame, textvariable=self.status_var, font=ent_font, width=13, state="readonly")
        cb_status['values'] = ("Paid", "Unpaid", "Pending")
        cb_status.grid(row=3, column=1, pady=pady_val, padx=10)

        tk.Label(form_frame, text="Payment Date:", font=lbl_font, bg="white").grid(row=4, column=0, pady=pady_val, padx=10, sticky="w")
        tk.Entry(form_frame, textvariable=self.payment_date_var, font=ent_font, width=15, borderwidth=1, relief="solid").grid(row=4, column=1, pady=pady_val, padx=10)

        # Buttons
        btn_frame = tk.Frame(form_frame, bg="white")
        btn_frame.place(x=10, y=300, width=300)

        btn_font_s = ("Arial", 10)
        btn_bg = "#e0e0e0"

        tk.Button(btn_frame, text="Add", width=7, bg=btn_bg, fg="black", font=btn_font_s, command=self.add_fee, relief="groove").grid(row=0, column=0, padx=3)
        tk.Button(btn_frame, text="Update", width=7, bg=btn_bg, fg="black", font=btn_font_s, command=self.update_fee, relief="groove").grid(row=0, column=1, padx=3)
        tk.Button(btn_frame, text="Delete", width=7, bg="#f5cfcf", fg="black", font=btn_font_s, command=self.delete_fee, relief="groove").grid(row=0, column=2, padx=3)
        tk.Button(btn_frame, text="Clear", width=7, bg=btn_bg, fg="black", font=btn_font_s, command=self.clear_fields, relief="groove").grid(row=0, column=3, padx=3)

        # Table Frame
        table_frame = tk.Frame(main_frame, bd=1, relief=tk.SOLID, bg="white")
        table_frame.place(x=340, y=0, width=500, height=400)

        scroll_y = ttk.Scrollbar(table_frame, orient=tk.VERTICAL)
        self.fee_table = ttk.Treeview(table_frame, columns=("fee_id", "student_id", "amount", "status", "payment_date"), yscrollcommand=scroll_y.set)
        
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_y.config(command=self.fee_table.yview)

        self.fee_table.heading("fee_id", text="Fee ID")
        self.fee_table.heading("student_id", text="Student ID")
        self.fee_table.heading("amount", text="Amount")
        self.fee_table.heading("status", text="Status")
        self.fee_table.heading("payment_date", text="Payment Date")
        
        self.fee_table['show'] = 'headings'
        self.fee_table.column("fee_id", width=50)
        self.fee_table.column("student_id", width=80)
        
        self.fee_table.pack(fill=tk.BOTH, expand=True)
        self.fee_table.bind("<ButtonRelease-1>", self.get_cursor)

        self.fetch_data()

    def add_fee(self):
        if self.student_id_var.get() == "" or self.amount_var.get() == "":
            messagebox.showerror("Error", "Student ID & Amount required")
            return
        
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            query = "INSERT INTO fees (student_id, amount, status, payment_date) VALUES (?, ?, ?, ?)"
            cursor.execute(query, (self.student_id_var.get(), self.amount_var.get(), self.status_var.get(), self.payment_date_var.get()))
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
            cursor.execute("SELECT * FROM fees")
            rows = cursor.fetchall()
            self.fee_table.delete(*self.fee_table.get_children())
            for row in rows:
                self.fee_table.insert('', tk.END, values=row)
            conn.commit()
        except:
            pass
        finally:
            conn.close()

    def clear_fields(self):
        self.fee_id_var.set("")
        self.student_id_var.set("")
        self.amount_var.set("")
        self.status_var.set("")
        self.payment_date_var.set("")

    def get_cursor(self, ev):
        cursor_row = self.fee_table.focus()
        contents = self.fee_table.item(cursor_row)
        row = contents['values']
        if row:
            self.fee_id_var.set(row[0])
            self.student_id_var.set(row[1])
            self.amount_var.set(row[2])
            self.status_var.set(row[3])
            self.payment_date_var.set(row[4])

    def update_fee(self):
        if self.fee_id_var.get() == "":
            return
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            query = "UPDATE fees SET student_id=?, amount=?, status=?, payment_date=? WHERE fee_id=?"
            cursor.execute(query, (self.student_id_var.get(), self.amount_var.get(), self.status_var.get(), self.payment_date_var.get(), self.fee_id_var.get()))
            conn.commit()
            self.fetch_data()
            self.clear_fields()
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            conn.close()

    def delete_fee(self):
        if self.fee_id_var.get() == "":
            return
        conn = database.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM fees WHERE fee_id=?", (self.fee_id_var.get(),))
            conn.commit()
            self.fetch_data()
            self.clear_fields()
        except:
            pass
        finally:
            conn.close()

if __name__ == "__main__":
    root = tk.Tk()
    app = FeeWindow(root)
    root.mainloop()
