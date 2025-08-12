from enum import Enum


class TemperatureUnitChoices(str, Enum):
    CELSIUS = "celsius"
    FAHRENHEIT = "fahrenheit"


class WeatherProviderChoices(str, Enum):
    ACCUWEATHER = "accuweather"
    NOAA = "noaa"
    WEATHER_DOT_COM = "weatherdotcom"
