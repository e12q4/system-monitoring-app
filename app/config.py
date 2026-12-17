from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    # Настройки базы данных
    POSTGRES_USER: str = "academy"
    POSTGRES_PASSWORD: str = "secret"
    POSTGRES_DB: str = "academy_support"
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432
    
    # Внутренний API-ключ для защиты эндпоинтов
    INTERNAL_API_KEY: str = "your-secret-key-change-in-production"
    
    # URL для формирования ссылок на файлы
    BASE_URL: str = "http://localhost:8000"
    
    @property
    def DATABASE_URL(self) -> str:
        return f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    return Settings()