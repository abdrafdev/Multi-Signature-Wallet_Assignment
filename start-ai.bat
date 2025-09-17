@echo off
echo Starting AI Risk Detection Service...
cd ai
if exist venv (
    echo Activating Python virtual environment...
    call venv\Scripts\activate.bat
) else (
    echo Warning: Python virtual environment not found. Please run setup first.
    pause
    exit /b 1
)

echo Installing/updating dependencies...
pip install -r requirements.txt

echo Starting Flask server on port 5000...
python app.py

pause
