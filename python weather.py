from dotenv import load_dotenv
import os
import requests
import time
load_dotenv()
API_KEY = os.getenv("API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(BASE_URL, params=params)

    # Task 2 — Handle rate limit properly
    if response.status_code == 429:
        print(" API rate limit reached (60 calls/min). Please wait and try again.")
        return

    if response.status_code != 200:
        print(" Failed to fetch weather data:", response.status_code)
        return

    data = response.json()

    print("Temperature:", data["main"]["temp"], "°C")
    print("Weather:", data["weather"][0]["description"])


# Task 3 — Privacy Protection
# We do NOT log the searched city because location data is considered personal data.
# According to privacy principles like GDPR (data minimization principle),
# applications should avoid storing or exposing user location unnecessarily.

city = input("Enter city name: ")
get_weather(city)
