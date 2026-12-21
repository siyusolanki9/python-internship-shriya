
import requests
import json

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 23.0225,
    "longitude": 72.5714,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
}

try:
    response = requests.get(
        url,
        params=params,
        timeout=10
    )

    if response.status_code == 200:

        data = response.json()

        weather = data["current"]

        print("----- Ahmedabad Weather -----")
        print("Temperature:", weather["temperature_2m"], "°C")
        print("Humidity:", weather["relative_humidity_2m"], "%")
        print("Wind Speed:", weather["wind_speed_10m"], "km/h")

        with open("weather_data.json", "w") as file:
            json.dump(data, file, indent=4)

        print("\nData saved successfully!")

    else:
        print("Error! Status Code:", response.status_code)

except requests.exceptions.ConnectionError:
    print("Error: Internet connection failed!")

except requests.exceptions.Timeout:
    print("Error: Request timed out!")

except requests.exceptions.RequestException as e:
    print("API Error:", e)

except (ValueError, KeyError) as e:
    print("Data Error:", e)
