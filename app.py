#!/usr/bin/env python3
"""
Party Drink Tracking App

A Flask-based web application for tracking drinks consumed by party guests
and calculating Blood Alcohol Content (BAC) in real-time using the Widmark formula.

Features:
- Guest interface on port 4000 for drink registration
- Host interface on port 4001 for monitoring and BAC tracking
- Real-time BAC calculations with safety indicators
- Interactive Plotly graphs showing alcohol levels over time
- Comprehensive drink database with alcohol percentages
- Guest management with customizable weights

API Endpoints:
- POST /api/register_drink: Register a drink for a guest
- GET /api/guest_drinks: Get all guest drink data
- GET /api/bac_data: Get BAC calculations for all guests
- GET /api/bac_graph: Get Plotly graph data for BAC visualization
- GET /images/<filename>: Serve drink images

Usage:
    python app.py [port]
    
    If no port is specified, defaults to 4000 (guest interface).
    Use port 4001 for host interface.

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

import os
import json
import csv
import time
import socket
from datetime import datetime, timedelta
from flask import Flask, render_template, request, jsonify, send_from_directory, redirect
from flask_cors import CORS
import pandas as pd
import plotly
import plotly.graph_objs as go
import plotly.utils

app = Flask(__name__)
CORS(app)

# Data storage
DRINKS_DATA = {}
GUEST_DRINKS = {}
GUEST_WEIGHTS = {}  # Default weights for BAC calculation

def get_local_ip():
    """
    Get the local IP address of the machine.
    
    Returns:
        str: The local IP address, or 'localhost' if unable to determine.
    """
    try:
        # Connect to a remote address to determine local IP
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except Exception:
        return "localhost"

def load_guests():
    """
    Load guest list from the guest-list file.
    
    Returns:
        list: A list of guest names, one per line from the file.
              Returns empty list if file doesn't exist.
    
    Note:
        The guest-list file should contain one guest name per line.
        Empty lines are automatically filtered out.
    """
    try:
        with open('guest-list', 'r') as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return []

def load_drinks():
    """
    Load drinks data from CSV file or return default drinks.
    
    Returns:
        dict: A dictionary where keys are drink names and values are dictionaries
              containing 'size_oz', 'alcohol_percent', and 'image_file' keys.
    
    Note:
        If drinks/drink-list.csv doesn't exist, returns a default set of drinks
        with common alcoholic beverages and their typical alcohol percentages.
        
    Example:
        {
            'Beer': {
                'size_oz': 12.0,
                'alcohol_percent': 5.0,
                'image_file': 'beer.jpg'
            }
        }
    """
    drinks = {}
    try:
        with open('drinks/drink-list.csv', 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                drinks[row['name']] = {
                    'size_oz': float(row['size_oz']),
                    'alcohol_percent': float(row['alcohol_percent']),
                    'image_file': row['image_file']
                }
    except FileNotFoundError:
        # Default drinks if file doesn't exist
        drinks = {
            'Beer': {'size_oz': 12, 'alcohol_percent': 5.0, 'image_file': 'beer.jpg'},
            'Wine': {'size_oz': 5, 'alcohol_percent': 12.0, 'image_file': 'wine.jpg'},
            'Vodka Shot': {'size_oz': 1.5, 'alcohol_percent': 40.0, 'image_file': 'vodka.jpg'},
            'Whiskey Shot': {'size_oz': 1.5, 'alcohol_percent': 40.0, 'image_file': 'whiskey.jpg'},
        }
    return drinks

def calculate_bac(weight_lbs, drinks_consumed, hours_elapsed):
    """
    Calculate Blood Alcohol Content using the Widmark formula.
    
    The Widmark formula is a scientific method for estimating blood alcohol content
    based on body weight, alcohol consumed, and time elapsed.
    
    Formula: BAC = (Alcohol consumed in grams / (Body weight in grams × r)) - (β × time)
    Where:
    - r = 0.68 (distribution ratio for men, 0.55 for women - using 0.68 as default)
    - β = 0.015 (average elimination rate per hour)
    
    Args:
        weight_lbs (float): Body weight in pounds. Defaults to 150 if <= 0.
        drinks_consumed (dict): Dictionary mapping drink names to quantities consumed.
        hours_elapsed (float): Hours since drinking began.
    
    Returns:
        float: Blood Alcohol Content as a decimal (e.g., 0.08 = 0.08% BAC).
               Minimum value is 0 (BAC cannot be negative).
    
    Note:
        This is an estimate and should not be used for legal or medical purposes.
        Individual metabolism varies significantly.
    """
    if weight_lbs <= 0:
        weight_lbs = 150  # Default weight
    
    # Convert weight to grams
    weight_grams = weight_lbs * 453.592
    
    # Calculate total alcohol consumed (in grams)
    total_alcohol_grams = 0
    for drink_name, count in drinks_consumed.items():
        if drink_name in DRINKS_DATA:
            drink = DRINKS_DATA[drink_name]
            # Convert oz to ml, then to grams (alcohol density ~0.789 g/ml)
            alcohol_ml = (drink['size_oz'] * 29.5735) * (drink['alcohol_percent'] / 100)
            alcohol_grams = alcohol_ml * 0.789
            total_alcohol_grams += alcohol_grams * count
    
    # Widmark formula
    r = 0.68  # Distribution ratio
    beta = 0.015  # Elimination rate per hour
    
    bac = (total_alcohol_grams / (weight_grams * r)) - (beta * hours_elapsed)
    return max(0, bac)  # BAC can't be negative

# Load data on startup
DRINKS_DATA = load_drinks()

@app.route('/')
def index():
    """
    Redirect root URL to guest interface.
    
    Returns:
        Flask redirect: Redirects to /guest route.
    """
    return redirect('/guest')

@app.route('/guest')
def guest_interface():
    """
    Render the guest interface for drink registration.
    
    Returns:
        Flask template: Renders guest.html with guest list and drink data.
    """
    guests = load_guests()
    local_ip = get_local_ip()
    return render_template('guest.html', guests=guests, drinks=DRINKS_DATA, local_ip=local_ip)

@app.route('/host')
def host_interface():
    """
    Render the host interface for monitoring party and BAC tracking.
    
    Returns:
        Flask template: Renders host.html with guest list and drink data.
    """
    guests = load_guests()
    local_ip = get_local_ip()
    return render_template('host.html', guests=guests, drinks=DRINKS_DATA, local_ip=local_ip)

@app.route('/api/register_drink', methods=['POST'])
def register_drink():
    """
    Register a drink consumption for a guest.
    
    Expects JSON data with:
    - guest (str): Name of the guest
    - drink (str): Name of the drink
    - weight (float, optional): Guest's weight in pounds (defaults to 150)
    
    Returns:
        JSON response: Success status and current drink count for the guest.
        
    Raises:
        400 Bad Request: If guest or drink is missing from request data.
    """
    data = request.json
    guest = data.get('guest')
    drink = data.get('drink')
    weight = data.get('weight', 150)  # Default weight
    
    if not guest or not drink:
        return jsonify({'error': 'Guest and drink required'}), 400
    
    if guest not in GUEST_DRINKS:
        GUEST_DRINKS[guest] = {}
        GUEST_WEIGHTS[guest] = weight
    
    if drink not in GUEST_DRINKS[guest]:
        GUEST_DRINKS[guest][drink] = 0
    
    GUEST_DRINKS[guest][drink] += 1
    
    return jsonify({'success': True, 'count': GUEST_DRINKS[guest][drink]})

@app.route('/api/guest_drinks')
def get_guest_drinks():
    """
    Get all drinks consumed by all guests.
    
    Returns:
        JSON response: Dictionary mapping guest names to their drink consumption.
                      Format: {guest_name: {drink_name: count, ...}, ...}
    """
    return jsonify(GUEST_DRINKS)

@app.route('/api/bac_data')
def get_bac_data():
    """
    Get Blood Alcohol Content data for all guests.
    
    Calculates current BAC for each guest based on their drink consumption,
    weight, and time elapsed since party start (assumed to be 2 hours ago).
    
    Returns:
        JSON response: Dictionary mapping guest names to their BAC data.
                      Format: {
                          guest_name: {
                              'bac': float,      # Current BAC as decimal
                              'drinks': dict,    # Drink consumption breakdown
                              'total_drinks': int, # Total drinks consumed
                              'weight': float    # Guest weight in pounds
                          }
                      }
    """
    bac_data = {}
    current_time = datetime.now()
    
    for guest, drinks in GUEST_DRINKS.items():
        # Assume party started 2 hours ago for demo
        party_start = current_time - timedelta(hours=2)
        hours_elapsed = (current_time - party_start).total_seconds() / 3600
        
        weight = GUEST_WEIGHTS.get(guest, 150)
        bac = calculate_bac(weight, drinks, hours_elapsed)
        
        bac_data[guest] = {
            'bac': round(bac, 3),
            'drinks': drinks,
            'total_drinks': sum(drinks.values()),
            'weight': weight
        }
    
    return jsonify(bac_data)

@app.route('/api/bac_graph')
def get_bac_graph():
    """
    Generate BAC graph data for Plotly visualization.
    
    Creates time series data showing BAC levels over time (0-4 hours) for all guests.
    Each guest gets a separate trace on the graph.
    
    Returns:
        JSON string: Plotly graph data encoded as JSON for frontend visualization.
                    Returns error message if no guest data is available.
    """
    guests = list(GUEST_DRINKS.keys())
    if not guests:
        return jsonify({'error': 'No data available'})
    
    # Generate time series data (last 4 hours)
    hours = list(range(0, 5))
    traces = []
    
    for guest in guests:
        weight = GUEST_WEIGHTS.get(guest, 150)
        drinks = GUEST_DRINKS.get(guest, {})
        
        bac_values = []
        for hour in hours:
            bac = calculate_bac(weight, drinks, hour)
            bac_values.append(bac)
        
        trace = go.Scatter(
            x=hours,
            y=bac_values,
            mode='lines+markers',
            name=guest,
            line=dict(width=2)
        )
        traces.append(trace)
    
    layout = go.Layout(
        title='Blood Alcohol Content Over Time',
        xaxis=dict(title='Hours Since Party Start'),
        yaxis=dict(title='BAC (%)'),
        hovermode='closest'
    )
    
    fig = go.Figure(data=traces, layout=layout)
    graphJSON = json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)
    
    return graphJSON

@app.route('/images/<filename>')
def serve_image(filename):
    """
    Serve drink images from the drinks directory.
    
    Args:
        filename (str): Name of the image file to serve.
    
    Returns:
        Flask response: Serves the requested image file from the drinks directory.
    """
    return send_from_directory('drinks', filename)

if __name__ == '__main__':
    import sys
    
    # Create drinks directory if it doesn't exist
    os.makedirs('drinks', exist_ok=True)
    
    # Create templates directory
    os.makedirs('templates', exist_ok=True)
    
    # Create static directory
    os.makedirs('static', exist_ok=True)
    
    # Determine which server to run based on command line or environment
    port = 4000  # Default to guest interface
    if len(sys.argv) > 1:
        port = int(sys.argv[1])
    elif 'FLASK_PORT' in os.environ:
        port = int(os.environ['FLASK_PORT'])
    
    interface_type = "Guest" if port == 4000 else "Host"
    local_ip = get_local_ip()
    
    print(f"Starting Party Drink Tracking App - {interface_type} Interface...")
    print(f"Guest interface: http://{local_ip}:4000/guest")
    print(f"Host interface: http://{local_ip}:4001/host")
    print(f"Current server running on port {port}")
    
    app.run(host='0.0.0.0', port=port, debug=True)
