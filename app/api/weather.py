import os
import requests

# ----------------------------
# 🌦️ WEATHER INTELLIGENCE CORE
# ----------------------------

API_KEY = os.getenv("WEATHER_API_KEY")  # optional (cloud-ready)
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"


# ----------------------------
# 🌍 MAIN WEATHER FUNCTION
# ----------------------------
def get_weather_data(location="Nairobi"):

    try:
        # ----------------------------
        # REAL API MODE (if key exists)
        # ----------------------------
        if API_KEY:

            params = {
                "q": location,
                "appid": API_KEY,
                "units": "metric"
            }

            response = requests.get(BASE_URL, params=params)
            data = response.json()

            return format_weather(data)

        # ----------------------------
        # FALLBACK MODE (NO API KEY)
        # ----------------------------
        return mock_weather(location)

    except Exception as e:

        return {
            "status": "error",
            "message": str(e),
            "fallback": mock_weather(location)
        }


# ----------------------------
# 🌦️ FORMAT REAL WEATHER DATA
# ----------------------------
def format_weather(data):

    return {
        "location": data.get("name"),
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "condition": data["weather"][0]["description"],
        "wind_speed": data["wind"]["speed"],
        "status": "live_data"
    }


# ----------------------------
# 🎭 MOCK WEATHER SYSTEM (FALLBACK)
# ----------------------------
def mock_weather(location):

    import random

    return {
        "location": location,
        "temperature": round(random.uniform(18, 32), 1),
        "humidity": random.randint(40, 85),
        "condition": "partly cloudy",
        "wind_speed": round(random.uniform(1, 6), 1),
        "status": "simulated_data"
    }