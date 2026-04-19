import tkinter as tk
from login_ui import LoginWindow
from database import initialize_database

def main():
    # Attempt to initialize database
    try:
        initialize_database()
    except Exception as e:
        print(f"Failed to initialize database: {e}")

    # Start Main App Loop starting with Login
    root = tk.Tk()
    root.title("School Management System")
    
    # Hide the root window since we will show TopLevel windows for modularity
    # Actually, let's use root for the login window to keep it simple, 
    # then destroy it and open dashboard, or manage frames.
    # We will manage frames / destroying windows.
    
    # Start the login win and pass root
    app = LoginWindow(root)
    root.mainloop()

if __name__ == "__main__":
    main()
