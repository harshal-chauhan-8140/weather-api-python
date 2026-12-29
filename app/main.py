from fastapi import FastAPI
from app.routers import weather 

app = FastAPI(title="weather-api")

app.include_router(weather.router)

@app.get("/health")
def health():
    return {
        "message": "your server is healthy and running"
    }