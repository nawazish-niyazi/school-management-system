import tkinter as tk
from tkinter import messagebox
import database

class LoginWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("School Management System - Login")
        self.root.geometry("400x300")
        self.root.eval('tk::PlaceWindow . center')
        
        # Simple light gray theme
        bg_col = "#f5f5f5"
        self.root.configure(bg=bg_col)

        # Layout styling
        title_label = tk.Label(self.root, text="Login to System", font=("Arial", 18, "bold"), bg=bg_col, fg="black")
        title_label.pack(pady=20)

        # Username
        frame1 = tk.Frame(self.root, bg=bg_col)
        frame1.pack(pady=10)
        lbl_username = tk.Label(frame1, text="Username:", font=("Arial", 11), bg=bg_col, fg="black", width=10, anchor='w')
        lbl_username.pack(side="left")
        self.entry_username = tk.Entry(frame1, font=("Arial", 11))
        self.entry_username.pack(side="left")

        # Password
        frame2 = tk.Frame(self.root, bg=bg_col)
        frame2.pack(pady=10)
        lbl_password = tk.Label(frame2, text="Password:", font=("Arial", 11), bg=bg_col, fg="black", width=10, anchor='w')
        lbl_password.pack(side="left")
        self.entry_password = tk.Entry(frame2, font=("Arial", 11), show="*")
        self.entry_password.pack(side="left")

        # Login button
        btn_login = tk.Button(self.root, text="Login", font=("Arial", 11, "bold"), bg="#0078d7", fg="white", command=self.login, width=15)
        btn_login.pack(pady=20)

    def login(self):
        username = self.entry_username.get()
        password = self.entry_password.get()

        conn = database.get_connection()
        if not conn:
            messagebox.showerror("Error", "Could not connect to database")
            return

        try:
            cursor = conn.cursor()
            query = "SELECT * FROM users WHERE username=? AND password=?"
            cursor.execute(query, (username, password))
            user = cursor.fetchone()
            
            if user:
                role = user[3]
                messagebox.showinfo("Success", f"Welcome {username}! Logged in as {role}.")
                # Open dashboard
                self.open_dashboard()
            else:
                messagebox.showerror("Error", "Invalid Username or Password")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {e}")
        finally:
            if conn:
                conn.close()

    def open_dashboard(self):
        self.root.destroy()
        from dashboard_ui import DashboardWindow
        dash_root = tk.Tk()
        app = DashboardWindow(dash_root)
        dash_root.mainloop()

if __name__ == "__main__":
    root = tk.Tk()
    app = LoginWindow(root)
    root.mainloop()
