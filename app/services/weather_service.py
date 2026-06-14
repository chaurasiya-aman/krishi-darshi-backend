"""
Weather Service
================
Integrates with the OpenWeatherMap "Current Weather Data" API to fetch
temperature, humidity, and rainfall for a given latitude/longitude, and
derives a simple "disease risk level" based on these values.
"""

import os
import httpx
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "")
OPENWEATHER_BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def calculate_disease_risk(temperature: float, humidity: float, rainfall: float) -> str:
    """
    Derives a simple disease risk level based on weather conditions.

    Most fungal plant diseases thrive in warm, humid, and wet conditions.
    This is a simplified heuristic:
      - High risk: high humidity (>80%) AND moderate-warm temps (15-30C) AND rainfall present
      - Medium risk: humidity 60-80% OR some rainfall
      - Low risk: otherwise (dry/cool/hot conditions less favorable to fungal spread)
    """
    if humidity > 80 and 15 <= temperature <= 30 and rainfall > 0:
        return "high"
    elif humidity > 60 or rainfall > 0:
        return "medium"
    else:
        return "low"


async def get_weather(lat: float, lon: float) -> dict:
    """
    Fetches current weather data from OpenWeatherMap for the given
    coordinates and returns a dict with temperature, humidity, rainfall,
    and a derived disease risk level.

    Raises an exception if the API key is missing or the request fails.
    """
    if not OPENWEATHER_API_KEY:
        raise ValueError(
            "OPENWEATHER_API_KEY is not set. Please add it to your .env file."
        )

    params = {
        "lat": lat,
        "lon": lon,
        "appid": OPENWEATHER_API_KEY,
        "units": "metric",  # returns temperature in Celsius
    }

    async with httpx.AsyncClient() as client:
        response = await client.get(OPENWEATHER_BASE_URL, params=params, timeout=10.0)
        response.raise_for_status()
        data = response.json()

    temperature = data.get("main", {}).get("temp", 0.0)
    humidity = data.get("main", {}).get("humidity", 0.0)

    # Rainfall - OpenWeatherMap returns 'rain' key only if there is rain.
    # It may contain '1h' or '3h' fields depending on data availability.
    rain_data = data.get("rain", {})
    rainfall = rain_data.get("1h", rain_data.get("3h", 0.0))

    disease_risk = calculate_disease_risk(temperature, humidity, rainfall)

    return {
        "temperature": round(float(temperature), 1),
        "humidity": round(float(humidity), 1),
        "rainfall": round(float(rainfall), 2),
        "diseaseRisk": disease_risk,
    }
