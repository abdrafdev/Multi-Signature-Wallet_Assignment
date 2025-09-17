@echo off
echo Starting AI-SafeWallet Development Environment...
echo.
echo This will start:
echo - AI Risk Detection Service (Flask) on port 5000
echo - React Frontend on port 3002
echo.
echo Make sure to have Python and Node.js installed.
echo.
pause

start "AI Service" cmd /k start-ai.bat
timeout /t 3 /nobreak >nul

start "Frontend" cmd /k start-frontend.bat

echo.
echo Starting all services...
echo - AI Service: http://localhost:5000
echo - Frontend: http://localhost:3002
echo.
echo Press any key to exit all services
pause

taskkill /f /im python.exe 2>nul
taskkill /f /im node.exe 2>nul
echo All services stopped.
