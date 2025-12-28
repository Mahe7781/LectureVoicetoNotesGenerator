@echo off
cd backend
if exist "venv" (
    call venv\Scripts\activate
) else (
    echo [WARNING] venv not found, trying global python...
)

python check_db.py
pause
