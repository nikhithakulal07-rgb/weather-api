


## Description

This project fetches real-time weather details (temperature and wind speed) for Mangalore and prints them directly in the terminal using Python.

## API Details

- API Name: Open-Meteo Weather API
- API Endpoint: https://api.open-meteo.com/v1/forecast?latitude=12.9141&longitude=74.8560&current_weather=true
- API Key: Not required (uses a public API, so no .env file is needed).

File Structure

- main.py - Contains the main Python code that connects to the API and displays the data.

How to Run the Application

1. Install the required library by running:
```bash
pip install requests
```
2. Run the Python script:
```bash
python main.py
```
