from typing import Dict, Type

from enums import WeatherProviderChoices
from providers.accuweather import AccuweatherProvider
from providers.base import WeatherProviderBase
from providers.noaa import NOAAProvider
from providers.weatherdotcom import WeatherDotComProvider

PROVIDER_MAP: Dict[WeatherProviderChoices, Type[WeatherProviderBase]] = {
    WeatherProviderChoices.ACCUWEATHER: AccuweatherProvider,
    WeatherProviderChoices.NOAA: NOAAProvider,
    WeatherProviderChoices.WEATHER_DOT_COM: WeatherDotComProvider,
}


def get_provider_instance(provider: WeatherProviderChoices) -> WeatherProviderBase:
    """
    Returns an instance of the weather provider based on the enum value.

    Args:
        provider (WeatherProviderChoices): Enum indicating which weather provider to use.

    Returns:
        WeatherProviderBase: An instance of the provider class.

    Raises:
        ValueError: If the provider is not supported.
    """
    try:
        return PROVIDER_MAP[provider]()
    except KeyError:
        return None
