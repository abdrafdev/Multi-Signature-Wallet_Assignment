@echo off
echo 🔐 AI-SafeWallet - Activating Python Virtual Environment...
echo.

REM Change to the ai directory
cd /d "%~dp0"

REM Activate virtual environment
call venv\Scripts\activate.bat

echo ✅ Virtual environment activated!
echo.
echo Available commands:
echo   python app.py          - Start AI Risk Detection service
echo   python risk_detector.py - Test the risk detector
echo   pip list               - Show installed packages
echo   deactivate             - Exit virtual environment
echo.

REM Keep the window open
cmd /k
