#!/bin/bash
echo "Starting backend..."
uvicorn api.server:app --port 8000 &
BACKEND_PID=$!

echo "Starting frontend..."
cd frontend
BROWSER=none npm start &
FRONTEND_PID=$!
cd ..

echo "Waiting for servers to start..."
sleep 15

echo "Running Playwright UI tests..."
pytest tests/ui/test_ui_refinements.py -v

echo "Killing servers..."
kill $BACKEND_PID
kill $FRONTEND_PID
