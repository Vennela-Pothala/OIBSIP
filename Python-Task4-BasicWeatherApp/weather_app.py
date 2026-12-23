import requests
from config import API_KEY
print("===== BASIC WEATHER APP =====")
city = input("Enter city name: ")
if city == "":
    print("Please enter a city name.")
else:
    url = "https://api.openweathermap.org/data/2.5/weather"
    parameters = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }
    try:
        response = requests.get(url, params=parameters)
        data = response.json()
        if response.status_code == 200:
            temperature = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            condition = data["weather"][0]["description"]
            wind_speed = data["wind"]["speed"]
            fahrenheit = (temperature * 9 / 5) + 32
            print("\n===== WEATHER DETAILS =====")
            print("City:", data["name"])
            print("Temperature:", temperature, "°C")
            print("Temperature:", round(fahrenheit, 2), "°F")
            print("Humidity:", humidity, "%")
            print("Condition:", condition)
            print("Wind Speed:", wind_speed, "m/s")
        elif response.status_code == 404:
            print("City not found. Please enter a valid city.")
        elif response.status_code == 401:
            print("Invalid API key. Please check your API key.")
        else:
            print("Unable to get weather information.")
    except requests.exceptions.RequestException:
        print("Network error. Please check your internet connection.")
