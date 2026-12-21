
import json
from api_utils import fetch_json

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 23.0225,
    "longitude": 72.5714,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
}

data = fetch_json(url, params)

if data is not None:

    weather = data["current"]

    print("----- Ahmedabad Weather -----")
    print("Temperature:", weather["temperature_2m"], "°C")
    print("Humidity:", weather["relative_humidity_2m"], "%")
    print("Wind Speed:", weather["wind_speed_10m"], "km/h")

    with open("weather_data.json", "w") as file:
        json.dump(data, file, indent=4)

    print("Data saved successfully!")

else:
    print("Weather data not available!")
