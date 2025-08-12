import httpx

from enums import TemperatureUnitChoices

from .base import WeatherProviderBase


class WeatherDotComProvider(WeatherProviderBase):
    base_url = "http://fake-weather.shipwell.com/weatherdotcom"

    async def get_temperature(self, lat: float, lon: float) -> tuple[float, str]:
        async with httpx.AsyncClient() as client:
            resp = await client.post(self.base_url, json={"lat": lat, "lon": lon})
            data = resp.json()
            channel_data = data["query"]["results"]["channel"]
            temp = channel_data["condition"]["temp"]
            unit = channel_data["units"]["temperature"]
            unit = (
                TemperatureUnitChoices.FAHRENHEIT
                if unit.upper() == "F"
                else TemperatureUnitChoices.CELSIUS
            )
            return float(temp), unit
