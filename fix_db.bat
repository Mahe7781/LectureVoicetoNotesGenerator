@echo off
cd backend
if exist "venv" (
    call venv\Scripts\activate
)

echo [INFO] Creating Database Tables...
python init_db.py
pause
