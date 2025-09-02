#!/bin/bash

echo "Party Drink Tracking App"
echo "========================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

# Check if virtual environment exists, create if not
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies if requirements.txt exists
if [ -f "requirements.txt" ]; then
    echo "Installing dependencies in virtual environment..."
    pip install -r requirements.txt
fi

# Create placeholder images if they don't exist
if [ ! -f "drinks/beer.jpg" ]; then
    echo "Creating placeholder drink images..."
    python create_placeholder_images.py
fi

# Get local IP address
LOCAL_IP=$(python3 -c "
import socket
try:
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.connect(('8.8.8.8', 80))
        print(s.getsockname()[0])
except:
    print('localhost')
")

echo ""
echo "Starting servers..."
echo "Guest interface: http://$LOCAL_IP:4000/guest"
echo "Host interface: http://$LOCAL_IP:4001/host"
echo ""
echo "Press Ctrl+C to stop both servers"
echo ""

# Start guest server in background
python app.py 4000 &
GUEST_PID=$!

# Wait a moment
sleep 2

# Start host server in background
python app.py 4001 &
HOST_PID=$!

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "Shutting down servers..."
    kill $GUEST_PID 2>/dev/null
    kill $HOST_PID 2>/dev/null
    exit 0
}

# Set trap to cleanup on Ctrl+C
trap cleanup SIGINT

# Wait for both processes
wait $GUEST_PID $HOST_PID
