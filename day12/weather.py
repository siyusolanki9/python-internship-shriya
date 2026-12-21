
import requests


url = "https://api.open-meteo.com/v1/forecast"


params = {
    "latitude": 23.0225,
    "longitude": 72.5714,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
}

response = requests.get(url, params=params, timeout=10)


data = response.json()

weather = data["current"]

print("----- Ahmedabad Weather -----")
print("Temperature:", weather["temperature_2m"], "°C")
print("Humidity:", weather["relative_humidity_2m"], "%")
print("Wind Speed:", weather["wind_speed_10m"], "km/h")
