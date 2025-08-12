from enums import TemperatureUnitChoices


def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """
    Convert a temperature value between Celsius and Fahrenheit.

    Args:
        value (float): The temperature value to convert.
        from_unit (str): The unit of the input value. Must be either "celsius" or "fahrenheit".
        to_unit (str): The desired output unit. Must be either "celsius" or "fahrenheit".

    Returns:
        float: The converted temperature value.

    Raises:
        ValueError: If either `from_unit` or `to_unit` is not supported.
    """
    if from_unit == to_unit:
        return value
    if (
        from_unit == TemperatureUnitChoices.CELSIUS
        and to_unit == TemperatureUnitChoices.FAHRENHEIT
    ):
        return (value * 9 / 5) + 32
    if (
        from_unit == TemperatureUnitChoices.FAHRENHEIT
        and to_unit == TemperatureUnitChoices.CELSIUS
    ):
        return (value - 32) * 5 / 9
    raise ValueError("Unsupported conversion")
