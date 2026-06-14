"""
Schemas for the /api/weather endpoint (Forecast page feature).
"""

from pydantic import BaseModel


class WeatherResponse(BaseModel):
    """
    Response shape returned by GET /api/weather.
    """
    temperature: float       # Temperature in Celsius
    humidity: float          # Humidity percentage
    rainfall: float          # Rainfall volume (mm) - last 1h/3h if available
    diseaseRisk: str         # "low" | "medium" | "high"
