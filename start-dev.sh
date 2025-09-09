#!/bin/bash

echo "Starting Jenkins POC - Vue.js + FastAPI Edition"
echo ""

echo "Installing Python dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "Failed to install Python dependencies"
    exit 1
fi

echo ""
echo "Installing Node.js dependencies..."
cd frontend
if [ ! -d "node_modules" ]; then
    npm install
    if [ $? -ne 0 ]; then
        echo "Failed to install Node.js dependencies"
        cd ..
        exit 1
    fi
fi
cd ..

echo ""
echo "Starting FastAPI backend on port 8000..."
uvicorn main:app --reload --port 8000 &
BACKEND_PID=$!

sleep 3

echo "Starting Vue.js frontend on port 3000..."
cd frontend
npm run dev &
FRONTEND_PID=$!
cd ..

echo ""
echo "Both services started!"
echo "Backend: http://localhost:8000"
echo "Frontend: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop both services"

# Trap Ctrl+C to kill both processes
trap 'kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit' INT

# Wait for both processes
wait