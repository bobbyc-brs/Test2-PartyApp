#!/usr/bin/env python3
"""
Comprehensive test script for the Party Drink Tracking App
Tests all API endpoints and functionality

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
from datetime import datetime

# Base URLs for both interfaces
GUEST_URL = "http://localhost:4000"
HOST_URL = "http://localhost:4001"

def test_api_endpoints():
    """Test all API endpoints"""
    print("🧪 Testing API Endpoints...")
    print("=" * 50)
    
    # Test 1: Get current guest drinks (should be empty initially)
    print("\n1. Testing GET /api/guest_drinks (initial state):")
    try:
        response = requests.get(f"{HOST_URL}/api/guest_drinks")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
    except Exception as e:
        print(f"   Error: {e}")
    
    # Test 2: Register drinks for multiple guests
    print("\n2. Testing POST /api/register_drink (registering drinks):")
    test_drinks = [
        {"guest": "Alice Johnson", "drink": "Beer"},
        {"guest": "Alice Johnson", "drink": "Vodka Shot"},
        {"guest": "Bob Smith", "drink": "Wine"},
        {"guest": "Carol Davis", "drink": "Whiskey Shot"},
        {"guest": "David Wilson", "drink": "Champagne"},
        {"guest": "Emma Brown", "drink": "Cocktail"},
        {"guest": "Frank Miller", "drink": "Rum Shot"},
        {"guest": "Grace Lee", "drink": "Gin Shot"},
        {"guest": "Henry Taylor", "drink": "Tequila Shot"},
        {"guest": "Ivy Chen", "drink": "Cider"}
    ]
    
    for drink_data in test_drinks:
        try:
            response = requests.post(
                f"{HOST_URL}/api/register_drink",
                json=drink_data,
                headers={"Content-Type": "application/json"}
            )
            print(f"   {drink_data['guest']} - {drink_data['drink']}: {response.json()}")
        except Exception as e:
            print(f"   Error registering {drink_data['drink']} for {drink_data['guest']}: {e}")
    
    # Test 3: Get updated guest drinks
    print("\n3. Testing GET /api/guest_drinks (after registration):")
    try:
        response = requests.get(f"{HOST_URL}/api/guest_drinks")
        print(f"   Status: {response.status_code}")
        drinks_data = response.json()
        print(f"   Total guests with drinks: {len(drinks_data)}")
        for guest, drinks in drinks_data.items():
            total_drinks = sum(drinks.values())
            print(f"   {guest}: {total_drinks} drinks")
    except Exception as e:
        print(f"   Error: {e}")
    
    # Test 4: Get BAC data
    print("\n4. Testing GET /api/bac_data:")
    try:
        response = requests.get(f"{HOST_URL}/api/bac_data")
        print(f"   Status: {response.status_code}")
        bac_data = response.json()
        print(f"   BAC data for {len(bac_data)} guests:")
        for guest, data in bac_data.items():
            print(f"   {guest}: BAC {data['bac']:.4f}%, {data['total_drinks']} drinks, weight {data['weight']} lbs")
    except Exception as e:
        print(f"   Error: {e}")
    
    # Test 5: Get BAC graph data
    print("\n5. Testing GET /api/bac_graph:")
    try:
        response = requests.get(f"{HOST_URL}/api/bac_graph")
        print(f"   Status: {response.status_code}")
        graph_data = response.json()
        if 'data' in graph_data:
            print(f"   Graph data generated with {len(graph_data['data'])} traces")
            print(f"   Time range: {graph_data['data'][0]['x']} hours")
        else:
            print(f"   Response: {graph_data}")
    except Exception as e:
        print(f"   Error: {e}")

def test_web_interfaces():
    """Test web interface accessibility"""
    print("\n🌐 Testing Web Interfaces...")
    print("=" * 50)
    
    # Test Guest Interface
    print("\n1. Testing Guest Interface (Port 4000):")
    try:
        response = requests.get(f"{GUEST_URL}/guest")
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            print("   ✅ Guest interface accessible")
            if "Party Drink Tracker - Guest" in response.text:
                print("   ✅ Guest interface content loaded correctly")
            else:
                print("   ⚠️  Guest interface content may have issues")
        else:
            print("   ❌ Guest interface not accessible")
    except Exception as e:
        print(f"   ❌ Error accessing guest interface: {e}")
    
    # Test Host Interface
    print("\n2. Testing Host Interface (Port 4001):")
    try:
        response = requests.get(f"{HOST_URL}/host")
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            print("   ✅ Host interface accessible")
            if "Party Drink Tracker - Host" in response.text:
                print("   ✅ Host interface content loaded correctly")
            else:
                print("   ⚠️  Host interface content may have issues")
        else:
            print("   ❌ Host interface not accessible")
    except Exception as e:
        print(f"   ❌ Error accessing host interface: {e}")

def test_drink_images():
    """Test drink image accessibility"""
    print("\n🖼️  Testing Drink Images...")
    print("=" * 50)
    
    drink_images = [
        "beer.jpg", "wine.jpg", "vodka.jpg", "whiskey.jpg",
        "rum.jpg", "tequila.jpg", "gin.jpg", "champagne.jpg",
        "cocktail.jpg", "cider.jpg"
    ]
    
    for image in drink_images:
        try:
            response = requests.get(f"{HOST_URL}/images/{image}")
            if response.status_code == 200:
                print(f"   ✅ {image}: Accessible")
            else:
                print(f"   ❌ {image}: Status {response.status_code}")
        except Exception as e:
            print(f"   ❌ {image}: Error - {e}")

def test_error_handling():
    """Test error handling for invalid requests"""
    print("\n⚠️  Testing Error Handling...")
    print("=" * 50)
    
    # Test invalid drink registration
    print("\n1. Testing invalid drink registration:")
    try:
        response = requests.post(
            f"{HOST_URL}/api/register_drink",
            json={"guest": "Invalid Guest", "drink": "Invalid Drink"},
            headers={"Content-Type": "application/json"}
        )
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
    except Exception as e:
        print(f"   Error: {e}")
    
    # Test non-existent endpoint
    print("\n2. Testing non-existent endpoint:")
    try:
        response = requests.get(f"{HOST_URL}/api/nonexistent")
        print(f"   Status: {response.status_code}")
        if response.status_code == 404:
            print("   ✅ 404 error handled correctly")
        else:
            print(f"   ⚠️  Unexpected status: {response.status_code}")
    except Exception as e:
        print(f"   Error: {e}")

def main():
    """Main test function"""
    print("🎉 Party Drink Tracking App - Comprehensive Test Suite")
    print("=" * 60)
    print(f"Test started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Wait for servers to be ready
    print("\n⏳ Waiting for servers to be ready...")
    time.sleep(2)
    
    try:
        test_api_endpoints()
        test_web_interfaces()
        test_drink_images()
        test_error_handling()
        
        print("\n🎊 All tests completed!")
        print("\n📱 To test the full application:")
        print("   Guest Interface: http://localhost:4000/guest")
        print("   Host Interface:  http://localhost:4001/host")
        print("\n💡 Try adding drinks through the guest interface and watch the host interface update!")
        
    except Exception as e:
        print(f"\n❌ Test suite failed with error: {e}")
        print("Make sure both servers are running on ports 4000 and 4001")

if __name__ == "__main__":
    main()
