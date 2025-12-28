@echo off
echo ===================================================
echo   Lecture Voice-to-Notes Generator - Startup
echo ===================================================

cd backend

if not exist "venv" (
    echo [INFO] Creating Python Virtual Environment...
    python -m venv venv
)

echo [INFO] Activating Virtual Environment...
call venv\Scripts\activate

echo [INFO] Installing Dependencies...
pip install -r requirements.txt

echo.
echo [INFO] Starting Backend Server...
echo [INFO] API will be available at http://127.0.0.1:8000
echo [INFO] Frontend is now SERVED by the backend (No more CORS issues!)
echo.

REM Open the HTTP URL, not the file URL
start "" "http://127.0.0.1:8000/"

uvicorn app.main:app --reload

pause
