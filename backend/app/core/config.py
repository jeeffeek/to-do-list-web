from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "To-do List API"
    database_url: str = "sqlite:///./tasks.db"

    class Config:
        env_file = ".env"


settings = Settings()
