import requests
from fastapi import HTTPException

from app.models.weather import Weather
from app.config import settings

def get_weather(latitude: float, longitude: float):
    try:
        response = requests.get(
        settings.METEO_WEATHER_API,
        params={"latitude": latitude, "longitude": longitude, "current": "temperature_2m,wind_speed_10m"},
        timeout=3
        )
    except requests.Timeout as exc:
        raise HTTPException(status_code=504, detail="Open-Meteo is too slow") from exc

    currentData = response.json()["current"]
    weather = Weather(
        temperature=currentData["temperature_2m"],
        wind_speed=currentData["wind_speed_10m"],
    )

    return weather
