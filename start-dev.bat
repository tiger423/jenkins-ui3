@echo off
echo Starting Jenkins POC - Vue.js + FastAPI Edition
echo.

echo Installing Python dependencies...
pip install -r requirements.txt
if %ERRORLEVEL% neq 0 (
    echo Failed to install Python dependencies
    pause
    exit /b 1
)

echo.
echo Installing Node.js dependencies...
cd frontend
if not exist node_modules (
    npm install
    if %ERRORLEVEL% neq 0 (
        echo Failed to install Node.js dependencies
        cd ..
        pause
        exit /b 1
    )
)
cd ..

echo.
echo Starting FastAPI backend on port 8000...
start "FastAPI Backend" cmd /k "uvicorn main:app --reload --port 8000"

timeout /t 3 /nobreak > nul

echo Starting Vue.js frontend on port 3000...
cd frontend
start "Vue Frontend" cmd /k "npm run dev"
cd ..

echo.
echo Both services started!
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo Press any key to exit...
pause > nul