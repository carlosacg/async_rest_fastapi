# async_rest_fastapi

This repository is a solution to a code challenge whose goal is to create a REST endpoint to get the current temperature at a specific latitude/longitude coordinate by querying multiple external weather services.

## Goal

Expose a REST endpoint that accepts:
- Latitude and longitude.
- One or more weather providers.
- (Optional) Desired temperature unit (Celsius or Fahrenheit).

The endpoint queries the specified external services, retrieves the current temperature, and returns the average temperature (if multiple providers are requested), along with details for each provider.

## External Services

Three simulated weather services are integrated:

- **Accuweather**  
  `GET http://fake-weather.shipwell.com/accuweather?latitude={lat}&longitude={lon}`

- **NOAA**  
  `GET http://fake-weather.shipwell.com/noaa?latlon={lat},{lon}`

- **Weather.com**  
  `POST http://fake-weather.shipwell.com/weatherdotcom`  
  Body: `{ "lat": ..., "lon": ... }`

Each service responds with a different JSON format, so the application implements adapters to normalize the information.

## Technical Details

- The endpoint validates input parameters.
- Allows querying multiple providers and returns the average temperature.
- Allows specifying the temperature unit in the response.
- The result includes the average and the details per provider.
- Built with FastAPI and uses in-memory caching for performance.
- The code is structured for easy extension to new providers.

## Usage Example

`GET /weather?latitude=44&longitude=33&provider=accuweather&provider=noaa&unit=fahrenheit`

Response:
```json
{
  "temperature": 55.0,
  "unit": "fahrenheit",
  "details": {
    "accuweather": 55.0,
    "noaa": 55.0
  }
}
```

## Installation and Running

- Install dependencies:
```
pip install -r requirements.txt
```

- Run the server:
```
uvicorn main:app --reload
```

## Project Structure
- main.py: FastAPI app setup.
- routes/weather.py: /weather endpoint implementation.
- providers/: Adapters for each external provider.
- utils.py: Utilities for unit conversion.
- models.py: Input/output data models.
- enums.py: Enums for units and providers.

## Extensibility

The design allows for easy addition of new providers by implementing a class in providers/ and registering it in the factory.