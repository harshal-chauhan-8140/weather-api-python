from fastapi import FastAPI

app = FastAPI(title="weather-api")

@app.get("/health")
def health():
    return {
        "message": "your server is healthy and running"
    }