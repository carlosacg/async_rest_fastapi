from abc import ABC, abstractmethod


class WeatherProviderBase(ABC):
    @abstractmethod
    async def get_temperature(self, lat: float, lon: float) -> tuple[float, str]:
        """Returns (temperature, unit)"""
        pass
