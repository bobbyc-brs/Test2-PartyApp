# Party Drink Tracking App 🍻

A Flask-based web application for tracking drinks consumed by party guests and calculating Blood Alcohol Content (BAC) in real-time.

**Copyright (C) 2025 Brighter Sight**

This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with this program. If not, see <https://www.gnu.org/licenses/>.

## Features

- **Guest Interface** (Port 4000): Easy drink registration for party guests
- **Host Interface** (Port 4001): Real-time monitoring and BAC tracking
- **BAC Calculation**: Uses Widmark formula for accurate blood alcohol content estimation
- **Interactive Graphs**: Plotly-powered charts showing BAC over time
- **Drink Database**: Comprehensive drink catalog with alcohol percentages and sizes
- **Guest Management**: Pre-loaded guest list with customizable weights

## Quick Start

### 1. Setup Virtual Environment

```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Run the Application

```bash
# Start Guest Interface (Port 4000)
python app.py 4000

# In another terminal, start Host Interface (Port 4001)
python app.py 4001
```

### 3. Access the Interfaces

- **Guest Interface**: http://localhost:4000/guest
- **Host Interface**: http://localhost:4001/host

## Testing the Application

### Automated Testing

Run the comprehensive test suite:

```bash
python test_app.py
```

This will test:
- ✅ All API endpoints
- ✅ Web interface accessibility
- ✅ Drink image serving
- ✅ Error handling
- ✅ BAC calculations

### Manual Testing

1. **Guest Interface Testing**:
   - Select a guest from the list
   - Enter their weight (optional, defaults to 150 lbs)
   - Click on drink images to register consumption
   - Watch real-time updates

2. **Host Interface Testing**:
   - Monitor guest drink consumption
   - View BAC calculations and safety levels
   - Analyze the interactive BAC graph
   - Track party statistics

### API Testing

Test the REST API endpoints directly:

```bash
# Register a drink
curl -X POST -H "Content-Type: application/json" \
  -d '{"guest": "Alice Johnson", "drink": "Beer"}' \
  http://localhost:4001/api/register_drink

# Get all guest drinks
curl http://localhost:4001/api/guest_drinks

# Get BAC data
curl http://localhost:4001/api/bac_data

# Get BAC graph data
curl http://localhost:4001/api/bac_graph
```

### Demonstration Script

Run the live demonstration:

```bash
python demo_usage.py
```

This simulates a realistic party scenario and shows all functionality.

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/register_drink` | POST | Register a drink for a guest |
| `/api/guest_drinks` | GET | Get all guest drink data |
| `/api/bac_data` | GET | Get BAC calculations for all guests |
| `/api/bac_graph` | GET | Get Plotly graph data for BAC visualization |
| `/images/<filename>` | GET | Serve drink images |

## Drink Database

The app includes a comprehensive drink database with:
- **Beer**: 12 oz, 5% ABV
- **Wine**: 5 oz, 12% ABV
- **Vodka Shot**: 1.5 oz, 40% ABV
- **Whiskey Shot**: 1.5 oz, 40% ABV
- **Rum Shot**: 1.5 oz, 40% ABV
- **Tequila Shot**: 1.5 oz, 40% ABV
- **Gin Shot**: 1.5 oz, 40% ABV
- **Champagne**: 4 oz, 12% ABV
- **Cocktail**: 6 oz, 15% ABV
- **Cider**: 12 oz, 4.5% ABV

## BAC Calculation

The app uses the **Widmark formula** for BAC calculation:

```
BAC = (Alcohol consumed in grams / (Body weight in grams × r)) - (β × time)
```

Where:
- `r` = 0.68 (distribution ratio for men, 0.55 for women)
- `β` = 0.015 (average elimination rate per hour)

## Safety Levels

- 🟢 **Safe**: BAC < 0.02%
- 🟡 **Caution**: BAC 0.02% - 0.05%
- 🟠 **Impaired**: BAC 0.05% - 0.08%
- 🔴 **Dangerous**: BAC > 0.08%

## File Structure

```
Test1-PartyApp/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── test_app.py           # Comprehensive test suite
├── demo_usage.py         # Live demonstration script
├── guest-list            # List of party guests
├── drinks/               # Drink database and images
│   ├── drink-list.csv    # Drink specifications
│   ├── beer.jpg          # Drink images
│   └── ...
└── templates/            # HTML templates
    ├── guest.html        # Guest interface
    └── host.html         # Host interface
```

## Troubleshooting

### Common Issues

1. **Port already in use**:
   ```bash
   # Kill existing processes
   pkill -f "python app.py"
   ```

2. **Dependencies not found**:
   ```bash
   # Reinstall in virtual environment
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Images not loading**:
   - Ensure drink images exist in `drinks/` directory
   - Check file permissions

### Debug Mode

The app runs in debug mode by default. Check the terminal output for any error messages.

## Contributing

To add new features:

1. **New Drinks**: Add to `drinks/drink-list.csv` and include image
2. **New Guests**: Add to `guest-list` file
3. **API Endpoints**: Extend `app.py` with new routes
4. **UI Enhancements**: Modify HTML templates

## License

This project is for educational and demonstration purposes. Please drink responsibly and never drink and drive.

---

**🎉 Happy Party Planning! Remember to stay safe and have fun! 🎉**
