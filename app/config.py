from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    METEO_WEATHER_API: str = "https://api.open-meteo.com/v1/forecast"

settings = Settings()