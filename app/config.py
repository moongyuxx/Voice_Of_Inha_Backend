from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    db_url: str
    phone_salt: str = "dev_salt"
    allowed_origins: str = "http://localhost:5173"

    model_config = SettingsConfigDict(
        env_file=".env", env_prefix="", case_sensitive=False
    )

settings = Settings()
