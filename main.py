import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=12.9141&longitude=74.8560&current_weather=true"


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
