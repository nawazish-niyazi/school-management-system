@echo off
setlocal
:: Ensure we are in the script's directory
cd /d "%~dp0"

echo ===========================================
echo   School Management System - Setup & Run
echo ===========================================
echo Current Folder: %cd%
echo.

:: 1. Check if Python is installed
echo [STEP 1] Checking Python...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Python is NOT found on your system.
    echo [!] Attempting to install Python via winget...
    winget install --id Python.Python.3.11 --exact --silent --accept-package-agreements --accept-source-agreements
    if %errorlevel% neq 0 (
        echo [ERROR] Automatic installation failed. 
        echo Please install Python manually from: https://www.python.org/downloads/
        pause
        exit /b
    )
    echo [SUCCESS] Python installed! Please RESTART this .bat file.
    pause
    exit /b
)
echo Python is ready.
echo.

:: 2. Create Virtual Environment (Optional but good for portability)
echo [STEP 2] Setting up local environment...
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)
call venv\Scripts\activate

:: 3. Installing requirements (SQLite is built-in)
echo [STEP 3] Installing necessary libraries...
:: Since we moved to SQLite, we don't need external DB drivers.
:: Standard libraries (tkinter, sqlite3) are included with Python on Windows.
:: If you have any other requirements, they would go here.
pip install --upgrade pip
if exist requirements.txt (
    pip install -r requirements.txt
)

echo.

:: 4. Seeding initial data (Optional/First time)
echo [STEP 4] Initializing Database...
:: Note: main.py already calls initialize_database()
:: But we can run seed_data.py if user wants fresh demo data.
if not exist "school.db" (
    echo Database not found. Creating and seeding with demo data...
    python seed_data.py
    python seed_results.py
) else (
    echo Database found. Skipping seeding.
)
echo.

:: 5. Starting the application
echo [STEP 5] Starting the School Management System...
python main.py

echo.
echo Application closed.
pause
