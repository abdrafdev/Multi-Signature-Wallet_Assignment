@echo off
echo Starting React Frontend...
cd frontend

echo Installing/updating dependencies...
npm install

echo Starting development server on port 3002...
set PORT=3002
npm start

pause
