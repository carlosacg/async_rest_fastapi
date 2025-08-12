import asyncio
from typing import List

from fastapi import APIRouter, HTTPException, Query
from fastapi_cache.decorator import cache

from enums import TemperatureUnitChoices
from models import WeatherResponse
from providers.provider_factory import get_provider_instance
from utils import convert_temperature

router = APIRouter()


@router.get("/", response_model=WeatherResponse)
@cache(expire=300) # cache for 5 minutes
async def get_weather(
    latitude: float = Query(..., ge=-90, le=90),
    longitude: float = Query(..., ge=-180, le=180),
    provider: List[str] = Query(..., alias="provider"),
    unit: TemperatureUnitChoices = Query(TemperatureUnitChoices.CELSIUS),
):
    tasks = []
    for name in provider:
        provider_instance = get_provider_instance(name)
        if provider_instance is None:
            raise HTTPException(status_code=400, detail=f"Unsupported provider: {name}")
        tasks.append(provider_instance.get_temperature(latitude, longitude))

    results = await asyncio.gather(*tasks, return_exceptions=True)

    temperatures = []
    details = {}

    for name, result in zip(provider, results):
        if isinstance(result, Exception):
            details[name] = "error"
            continue
        temp, original_unit = result
        converted = convert_temperature(temp, original_unit, unit)
        temperatures.append(converted)
        details[name] = round(converted, 2)

    if not temperatures:
        raise HTTPException(status_code=502, detail="All providers failed")

    avg_temp = round(sum(temperatures) / len(temperatures), 2)

    return WeatherResponse(temperature=avg_temp, unit=unit, details=details)
