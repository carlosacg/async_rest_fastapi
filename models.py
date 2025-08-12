from pydantic import BaseModel


class WeatherResponse(BaseModel):
    temperature: float
    unit: str
    details: dict
