#!/usr/bin/env python3
"""
Script to run both guest and host servers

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

def run_guest_server():
    """Run guest server on port 4000"""
    print("Starting Guest Server on port 4000...")
    subprocess.run([sys.executable, "app.py"])

def run_host_server():
    """Run host server on port 4001"""
    print("Starting Host Server on port 4001...")
    # Modify the app to run on port 4001
    os.environ['FLASK_PORT'] = '4001'
    subprocess.run([sys.executable, "app.py"])

if __name__ == "__main__":
    print("Party Drink Tracking App")
    print("========================")
    print("Starting both servers...")
    print("Guest interface: http://localhost:4000/guest")
    print("Host interface: http://localhost:4001/host")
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
