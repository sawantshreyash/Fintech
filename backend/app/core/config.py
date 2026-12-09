from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "RecoverIQ API"
    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/recoveriq"
    secret_key: str = "development-only-change-me"
    cors_origins: list[str] = ["http://localhost:5173"]

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
