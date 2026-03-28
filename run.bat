@echo off
REM FinFlow - Quick Start Script for Windows

echo.
echo ========================================
echo  FinFlow - Bank Statement Analyzer
echo ========================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python not found. Please install Python 3.9+
    pause
    exit /b 1
)

REM Check .venv
if not exist ".venv\" (
    echo Creating virtual environment...
    python -m venv .venv
)

REM Activate .venv
echo Activating virtual environment...
call .venv\Scripts\activate.bat

REM Check dependencies
echo Checking dependencies...
pip show flask >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
)

REM Start server
echo.
echo Starting FinFlow Backend...
echo Dashboard: http://127.0.0.1:5000
echo.
start http://127.0.0.1:5000
python backend/app.py

pause
