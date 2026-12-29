from fastapi import APIRouter, HTTPException, Query
from typing import Annotated

from app.models.weather import Weather
from app.services import weather as service

router = APIRouter(prefix="/weather", tags=["weather"])

@router.get("", response_model=Weather)
def get_weather(
    latitude: Annotated[float, Query(ge=-90, le=90)],
    longitude: Annotated[float, Query(ge=-180, le=180)],
):
    return service.get_weather(latitude, longitude)