import os
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Set this to True to use mock data, False to use real TMDB and Gemini APIs
    USE_MOCK_DATA: bool = True
    
    # API Keys (required if USE_MOCK_DATA is False)
    TMDB_API_KEY: str = ""
    GEMINI_API_KEY: str = ""
    
    # Server configuration
    PORT: int = 8000
    HOST: str = "0.0.0.0"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()
