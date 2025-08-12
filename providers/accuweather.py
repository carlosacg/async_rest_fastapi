import httpx

from enums import TemperatureUnitChoices

from .base import WeatherProviderBase


class AccuweatherProvider(WeatherProviderBase):
    base_url = "http://fake-weather.shipwell.com/accuweather"

    async def get_temperature(self, lat: float, lon: float) -> tuple[float, str]:
        url = f"{self.base_url}?latitude={lat}&longitude={lon}"
        async with httpx.AsyncClient() as client:
            resp = await client.get(url)
            data = resp.json()
            temperature = data["simpleforecast"]["forecastday"][0]["current"][
                TemperatureUnitChoices.FAHRENHEIT
            ]
            return float(temperature), TemperatureUnitChoices.FAHRENHEIT
