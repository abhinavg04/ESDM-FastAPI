from pydantic_core import BaseSettings


class Settings(BaseSettings):
    SECRET_KEY: str
    DATABASE_URL: str

settings = Settings()
