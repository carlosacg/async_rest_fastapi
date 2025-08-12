import httpx

from enums import TemperatureUnitChoices

from .base import WeatherProviderBase


class NOAAProvider(WeatherProviderBase):
    base_url = "http://fake-weather.shipwell.com/noaa"

    async def get_temperature(self, lat: float, lon: float) -> tuple[float, str]:
        url = f"{self.base_url}?latlon={lat},{lon}"
        async with httpx.AsyncClient() as client:
            resp = await client.get(url)
            data = resp.json()
            temp_f = data["today"]["current"][TemperatureUnitChoices.FAHRENHEIT]
            return float(temp_f), TemperatureUnitChoices.FAHRENHEIT
