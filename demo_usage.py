#!/usr/bin/env python3
"""
Demonstration script for the Party Drink Tracking App

This module provides a live demonstration of the Party Drink Tracking App
by simulating a realistic party scenario. It shows how to use the API
endpoints programmatically and demonstrates the application's capabilities.

Features Demonstrated:
- Drink registration for multiple guests
- Real-time party status monitoring
- BAC calculations and safety analysis
- Graph data generation
- API usage examples

Usage:
    python demo_usage.py
    
    Make sure the host server is running on port 4001.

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

import requests
import json
import time
import socket

def get_local_ip():
    """Get the local IP address of the machine."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except Exception:
        return "localhost"

# Base URLs
LOCAL_IP = get_local_ip()
HOST_URL = f"http://{LOCAL_IP}:4001"

def demonstrate_party_scenario():
    """
    Demonstrate a realistic party scenario with multiple guests and drinks.
    
    Simulates a party where guests arrive and consume various alcoholic beverages.
    Shows real-time updates of drink consumption, BAC calculations, and party
    statistics. Demonstrates the application's ability to track multiple guests
    simultaneously and provide safety analysis.
    
    The demonstration includes:
    - Multiple guests arriving at different times
    - Various drink types being consumed
    - Real-time BAC calculations
    - Safety status indicators
    - Graph data generation
    
    Prints detailed party status and BAC analysis throughout the scenario.
    """
    print("🎉 Party Drink Tracking App - Live Demonstration")
    print("=" * 60)
    
    # Clear any existing data
    print("\n🧹 Clearing existing data...")
    # Note: The app doesn't have a clear endpoint, so we'll work with existing data
    
    # Simulate a party scenario
    print("\n🎊 Simulating a party scenario...")
    
    # Alice arrives and starts drinking
    print("\n👩 Alice Johnson arrives at the party...")
    drinks_for_alice = ["Beer", "Beer", "Vodka Shot"]
    for drink in drinks_for_alice:
        response = requests.post(
            f"{HOST_URL}/api/register_drink",
            json={"guest": "Alice Johnson", "drink": drink}
        )
        print(f"   Alice drinks: {drink}")
        time.sleep(0.5)
    
    # Bob arrives and has some wine
    print("\n👨 Bob Smith arrives and enjoys wine...")
    drinks_for_bob = ["Wine", "Wine"]
    for drink in drinks_for_bob:
        response = requests.post(
            f"{HOST_URL}/api/register_drink",
            json={"guest": "Bob Smith", "drink": drink}
        )
        print(f"   Bob drinks: {drink}")
        time.sleep(0.5)
    
    # Carol arrives and has whiskey
    print("\n👩 Carol Davis arrives and orders whiskey...")
    response = requests.post(
        f"{HOST_URL}/api/register_drink",
        json={"guest": "Carol Davis", "drink": "Whiskey Shot"}
    )
    print("   Carol drinks: Whiskey Shot")
    
    # David arrives and has champagne
    print("\n👨 David Wilson arrives and celebrates with champagne...")
    response = requests.post(
        f"{HOST_URL}/api/register_drink",
        json={"guest": "David Wilson", "drink": "Champagne"}
    )
    print("   David drinks: Champagne")
    
    # Emma arrives and has a cocktail
    print("\n👩 Emma Brown arrives and orders a cocktail...")
    response = requests.post(
        f"{HOST_URL}/api/register_drink",
        json={"guest": "Emma Brown", "drink": "Cocktail"}
    )
    print("   Emma drinks: Cocktail")
    
    # Show current party status
    print("\n📊 Current Party Status:")
    print("-" * 40)
    
    # Get guest drinks
    response = requests.get(f"{HOST_URL}/api/guest_drinks")
    drinks_data = response.json()
    
    for guest, drinks in drinks_data.items():
        total_drinks = sum(drinks.values())
        drink_list = ", ".join([f"{count}x {drink}" for drink, count in drinks.items()])
        print(f"   {guest}: {total_drinks} drinks ({drink_list})")
    
    # Show BAC calculations
    print("\n🍷 Blood Alcohol Content (BAC) Analysis:")
    print("-" * 40)
    
    response = requests.get(f"{HOST_URL}/api/bac_data")
    bac_data = response.json()
    
    for guest, data in bac_data.items():
        bac_percent = data['bac'] * 100  # Convert to percentage
        if bac_percent < 0.02:
            status = "🟢 Safe"
        elif bac_percent < 0.05:
            status = "🟡 Caution"
        elif bac_percent < 0.08:
            status = "🟠 Impaired"
        else:
            status = "🔴 Dangerous"
        
        print(f"   {guest}: {bac_percent:.4f}% BAC - {status}")
    
    # Show graph data availability
    print("\n📈 BAC Graph Data:")
    print("-" * 40)
    
    response = requests.get(f"{HOST_URL}/api/bac_graph")
    graph_data = response.json()
    
    if 'data' in graph_data:
        print(f"   ✅ Graph data available for {len(graph_data['data'])} guests")
        print(f"   📊 Time range: {graph_data['data'][0]['x']} hours")
        print(f"   🎯 Graph can be viewed in the host interface")
    else:
        print("   ❌ Graph data not available")
    
    print("\n🎯 Next Steps:")
    print(f"   1. Open Guest Interface: http://{LOCAL_IP}:4000/guest")
    print(f"   2. Open Host Interface:  http://{LOCAL_IP}:4001/host")
    print("   3. Add more drinks through the guest interface")
    print("   4. Watch real-time updates in the host interface")
    print("   5. View the interactive BAC graph")

def show_api_usage():
    """
    Display API usage examples and endpoint documentation.
    
    Shows developers how to interact with the Party Drink Tracking App API
    programmatically. Includes examples for all major endpoints and their
    expected request/response formats.
    
    Covers:
    - Drink registration endpoint
    - Data retrieval endpoints
    - Image serving
    - Request/response formats
    """
    print("\n🔌 API Usage Examples:")
    print("=" * 50)
    
    print("\n1. Register a drink:")
    print("   POST /api/register_drink")
    print("   Body: {\"guest\": \"Guest Name\", \"drink\": \"Drink Name\"}")
    
    print("\n2. Get all guest drinks:")
    print("   GET /api/guest_drinks")
    
    print("\n3. Get BAC data:")
    print("   GET /api/bac_data")
    
    print("\n4. Get BAC graph data:")
    print("   GET /api/bac_graph")
    
    print("\n5. Access drink images:")
    print("   GET /images/{filename}")
    print("   Example: /images/beer.jpg")

if __name__ == "__main__":
    try:
        demonstrate_party_scenario()
        show_api_usage()
    except Exception as e:
        print(f"\n❌ Demonstration failed: {e}")
        print("Make sure the host server is running on port 4001")
