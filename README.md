# school Management System 🎓

ye ek complete **school Management System** hai jise Python aur MySQL ka use karke banaya gaya hai. Isme aap students, teachers, subjects, attendance, results aur fees ko aasani se manage kar sakte ho. Iska interface simple aur user-friendly hai taki non-tech log bhi ise bina kisi dikkat ke chala sake.

---

## 🛠️ Requirements (Setup ke liye kya chahiye)

Is project ko chalane ke liye aapke computer me ye chizen honi chahiye:
1.  **Python 3.x**: (Python ki official website se download kar sakte ho).
2.  **MySQL Server**: (Aap XAMPP use kar sakte ho ya fir direct MySQL Installer).
3.  **mysql-connector-python**: Python aur Database ko connect karne ke liye ye library zaroori hai.

---

## 🚀 Complete Setup Guide (Non-Tech Walon ke liye)

Agar aapko coding nahi aati, toh bhi tension mat lo! Bas ye steps follow karo:

1.  **Install Python**: Python download karke install karo. Install karte waqt **"Add Python to PATH"** waale box ko tick zaroor karna.
2.  **Install MySQL**: XAMPP ya MySQL install karo aur uska **root password** dhyan me rakho.
3.  **Install Library**: Terminal ya Command Prompt (CMD) open karo aur ye command likho:
    ```bash
    pip install mysql-connector-python
    ```
4.  **Update SQL Password**:
    *   `database.py` file ko open karo (Notepad ya kisi bhi editor me).
    *   **Line number 9** aur **Line number 22** pe jao.
    *   Wahan `password="sql140979"` likha hoga, us "sql140979" ko hata kar apna MySQL ka password likh do.
5.  **Run Project**:
    *   Ab bas `main.py` file pe double click karo ya CMD me `python main.py` likh ke enter maaro.
    *   Pehli baar run hone pe ye apne aap database aur saari tables bana dega.

---

## 📁 File Structure & Kaam Kaaj (Kiska kya kaam hai?)

### Root Files:
*   **`main.py`**: Ye app ka entry point hai. Jab aap ise run karte ho, toh ye sabse pehle database check karta hai aur fir **Login Screen** open karta hai.
*   **`database.py`**: Ye poore project ki "reerh ki haddi" (backbone) hai. Database se connection banana aur tables create karna isi ka kaam hai.
*   **`login_ui.py`**: Isme login ka design aur logic hai. Sirf sahi Username aur Password daalne pe hi Dashboard khulega.
*   **`dashboard_ui.py`**: Ye main screen hai jahan se aap saare modules (Student, Teacher, etc.) ko access kar sakte ho. Isme "Total Students" aur "Total Fees" jaise stats bhi dikhte hain.
*   **`seed_data.py`**: Iska kaam database me kuch dummy data (sample data) insert karna hai taki aap app ko test kar sako.

### Modules Folder (Core Logic):
*   **`student_ui.py`**: Yahan se new student add hota hai, purane records update hote hain ya delete hote hain.
*   **`teacher_ui.py`**: Teachers ki details manage karne ke liye.
*   **`subject_ui.py`**: Konsi class me kon sa subject hai aur kon teacher padhayega, wo yahan handle hota hai.
*   **`attendance_ui.py`**: Students ki daily attendance mark karne ke liye.
*   **`fee_ui.py`**: Students ki fees record karne aur 'Paid/Unpaid' status dekhne ke liye.
*   **`result_ui.py`**: Exam results aur marks manage karne ke liye.

---

## 💡 Functions aur Unke Peeche ka Logic (Example ke saath)

1.  **`initialize_database()` (in `database.py`)**:
    *   **Logic**: Ye function check karta hai ki `school_management` naam ka database hai ya nahi. Agar nahi hai, toh ye use banata hai aur saari zaroori tables (students, teachers, etc.) create kar deta hai.
    *   **Example**: Jab aap pehli baar setup karte ho, toh aapko manually SQL me jaake table banane ki zaroorat nahi padti, ye function wahi kaam automation se kar deta hai.

2.  **`refresh_stats()` (in `dashboard_ui.py`)**:
    *   **Logic**: Ye SQL ke `COUNT` aur `SUM` functions ka use karke database se live data nikaalta hai.
    *   **Example**: Dashboard pe jo "Total Students: 50" dikhta hai, wo ye function database se `SELECT COUNT(*) FROM students` query chala kar lata hai.

3.  **`get_connection()`**:
    *   **Logic**: Har baar jab bhi aapko data save ya delete karna hota hai, ye function MySQL ke saath ek "bridge" (connection) banata hai. Iske bina database se baat nahi ho sakti.

4.  **Roll Number Logic**:
    *   Project me roll numbers ka ek pattern hai (jaise Section-Class-RollNo). Isse data organize rehta hai aur duplicate entry nahi hoti.

---

## 📘 User Manual (Kaise use karein?)

1.  **Login**:
    *   Username: `admin`
    *   Password: `admin123`
2.  **Dashboard**: Saamne aapko stats dikhenge. Agar stats purane lag rahe hain toh "Refresh Dashboard" button daba dena.
3.  **Student Add Kaise Karein?**:
    *   "Manage Students" pe click karein.
    *   Saari details bharein aur "Add/Save" button dabayein.
    *   Data niche waali table (Treeview) me dikhne lagega.
4.  **Fees Update Kaise Karein?**:
    *   "Manage Fees" module me jayein.
    *   Student select karein aur agar usne paise de diye hain toh status 'Paid' karke update kar dein.
5.  **Result Update**:
    *   "Manage Results" me jaake subject select karein aur marks enter karke save karein.

---

## 📦 Libraries Used
*   **Tkinter**: Project ka layout aur buttons banane ke liye.
*   **MySQL-Connector**: Database ke saath data exchange karne ke liye.
*   **Messagebox**: User ko notifications (Success/Error) dikhane ke liye.

---

**Note**: password change karna mat bhulna `database.py` me, warna "Connection Error" aayega! 

baki detail thesis me hai whn se aap padh sakte hain.
ERD
DFD
Future scope
