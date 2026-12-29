import requests

url = "https://open-meteo.com"


print("Fetching live weather data...")

response = requests.get(url)


if response.status_code == 200:
   
    data = response.json()
    
    weather = data["current_weather"]
    temp = weather["temperature"]
    wind = weather["windspeed"]
    time = weather["time"]
   
    print("\n--- Current Weather in Mangalore ---")
    print("Time:", time)
    print("Temperature:", temp, "°C")
    print("Wind Speed:", wind, "km/h")
else:
    print("Failed to fetch data. Error code:", response.status_code)
