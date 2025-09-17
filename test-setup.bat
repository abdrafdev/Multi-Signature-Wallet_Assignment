@echo off
echo Testing AI-SafeWallet Setup...
echo.

echo Testing Python availability...
python --version
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Python is not available
    pause
    exit /b 1
)

echo.
echo Testing Node.js availability...
node --version
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Node.js is not available
    pause
    exit /b 1
)

echo.
echo Testing AI Service dependencies...
cd ai
if exist venv (
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
    python -c "import flask; import sklearn; print('AI Service dependencies OK')"
) else (
    echo WARNING: Virtual environment not found - installing dependencies globally...
    pip install flask flask-cors scikit-learn numpy pandas joblib python-dotenv requests
    python -c "import flask; import sklearn; print('AI Service dependencies installed')"
)

echo.
echo Testing AI Risk Detector...
python -c "from risk_detector import RiskDetector; r=RiskDetector(); print('Risk Detector OK')"

cd ..

echo.
echo Testing Frontend dependencies...
cd frontend
if exist node_modules (
    echo Frontend dependencies already installed
) else (
    echo Installing frontend dependencies...
    npm install
)
cd ..

echo.
echo ======================
echo Setup test completed!
echo ======================
echo.
echo You can now start the services:
echo 1. Run start-all.bat to start all services
echo 2. Or start them individually:
echo    - start-ai.bat (AI service)
echo    - start-frontend.bat (React frontend)
echo.
pause
