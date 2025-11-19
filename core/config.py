from typing import Literal

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    MODE: Literal["LOCAL", "DEV", "PROD"]
    LOG_LEVEL: str
    TZ: str
    SITE_BASE_URL: str

    POSTGRES_HOST: str
    POSTGRES_DB: str
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_PORT: str

    @property
    def DATABASE_URL(self) -> str:
        return f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"

    SECRET_KEY: str
    BOT_TOKEN: str

    ADMIN_USERNAME: str
    ADMIN_PASSWORD: str

    class Config:
        env_file = ".envs/.env"


settings = Settings()
