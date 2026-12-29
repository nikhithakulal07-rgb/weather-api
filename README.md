
## Description

This project fetches real-time weather details (temperature and wind speed) for Mangalore and prints them directly in the terminal using Python.

## API Details

- API Name: Open-Meteo Weather API
- API Endpoint: https://api.open-meteo.com/v1/forecast?latitude=12.9141&longitude=74.8560&current_weather=true
- API Key: Not required (uses a free public API, so no .env file is needed).

## Code File

- `main.py` - Main Python file containing the API integration code.

## How to Run

1. Download or clone this repository to your computer.
2. Open the project folder in VS Code or terminal.
3. Install the requests library:
   ```bash
   pip install requests
   ```
4. Run the program:
   ```bash
   python main.py
   ```