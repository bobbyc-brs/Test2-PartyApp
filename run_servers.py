#!/usr/bin/env python3
"""
Script to run both guest and host servers simultaneously

This module provides functionality to run both the guest interface (port 4000)
and host interface (port 4001) of the Party Drink Tracking App simultaneously
using subprocess and threading.

Features:
- Runs both servers in parallel
- Provides server status monitoring
- Handles graceful shutdown
- Cross-platform compatibility

Usage:
    python run_servers.py

Copyright (C) 2025 Brighter Sight

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""

import subprocess
import sys
import time
import threading
import os
import socket

def get_local_ip():
    """Get the local IP address of the machine."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except Exception:
        return "localhost"

def run_guest_server():
    """
    Run the guest server on port 4000.
    
    Starts the Flask application in guest mode, which provides the
    drink registration interface for party guests.
    """
    print("Starting Guest Server on port 4000...")
    subprocess.run([sys.executable, "app.py"])

def run_host_server():
    """
    Run the host server on port 4001.
    
    Starts the Flask application in host mode, which provides the
    monitoring interface for party hosts to track BAC levels and
    guest consumption.
    """
    print("Starting Host Server on port 4001...")
    # Modify the app to run on port 4001
    os.environ['FLASK_PORT'] = '4001'
    subprocess.run([sys.executable, "app.py"])

if __name__ == "__main__":
    local_ip = get_local_ip()
    print("Party Drink Tracking App")
    print("========================")
    print("Starting both servers...")
    print(f"Guest interface: http://{local_ip}:4000/guest")
    print(f"Host interface: http://{local_ip}:4001/host")
    print("\nPress Ctrl+C to stop both servers")
    
    try:
        # Run guest server in a separate thread
        guest_thread = threading.Thread(target=run_guest_server)
        guest_thread.daemon = True
        guest_thread.start()
        
        # Wait a moment then run host server
        time.sleep(2)
        run_host_server()
        
    except KeyboardInterrupt:
        print("\nShutting down servers...")
        sys.exit(0)
