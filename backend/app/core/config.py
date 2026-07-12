from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    app_name: str = "Nexus 6"
    app_env: str = "dev"
    database_url: str = "sqlite:///./nexus6.db"
    cors_origins: str = "http://localhost:5177,http://127.0.0.1:5177"
    mesh_port: int = 8013
    node_timeout_seconds: int = 30
