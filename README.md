# Weather API

## What can we do?

- Get the current temperature and wind speed for any location: `GET /weather?latitude=19.07&longitude=72.87`
- Get a clear error if the latitude or longitude is invalid, or if the weather service is too slow
- Check that the server is running: `GET /health`

## What we used

- Python 3.12+ and uv
- FastAPI and Pydantic
- Requests
- Open-Meteo API (weather data)
