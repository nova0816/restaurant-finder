from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings from environment variables"""

    # API Keys
    google_maps_api_key: str
    anthropic_api_key: Optional[str] = None
    openai_api_key: Optional[str] = None

    # API Configuration
    api_host: str = "0.0.0.0"
    api_port: int = 8000

    # Search Configuration
    default_search_radius: int = 5000  # meters
    max_results: int = 10
    min_rating: float = 3.5

    # CORS
    cors_origins: list = ["http://localhost:3000", "http://localhost:3001"]

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
