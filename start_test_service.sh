#!/bin/bash

# Function to start a service in a new terminal window
start_service() {
    osascript -e "tell application \"Terminal\"
        do script \"cd $(pwd) && $1\"
    end tell"
}

# Get the absolute path to the project directory
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Initialize and start backend
echo "Initializing backend environment..."
if [ ! -d "$PROJECT_DIR/backend/venv" ]; then
    python3 -m venv "$PROJECT_DIR/backend/venv"
    start_service "cd $PROJECT_DIR/backend && source venv/bin/activate && pip install -r requirements.txt && uvicorn main:app --reload --host 0.0.0.0 --port 8000"
else
    start_service "cd $PROJECT_DIR/backend && source venv/bin/activate && uvicorn main:app --reload --host 0.0.0.0 --port 8000"
fi

# Wait for backend to start
sleep 3

# Initialize test service environment
echo "Initializing test service environment..."
if [ ! -d "$PROJECT_DIR/test_service/venv" ]; then
    python3 -m venv "$PROJECT_DIR/test_service/venv"
    start_service "cd $PROJECT_DIR/test_service && source venv/bin/activate && pip install -r requirements.txt && python send_camera.py"
else
    start_service "cd $PROJECT_DIR/test_service && source venv/bin/activate && python send_camera.py"
    start_service "cd $PROJECT_DIR/test_service && source venv/bin/activate && python  test_service.py"
fi

# Wait for test service to start
sleep 10


