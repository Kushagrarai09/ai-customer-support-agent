from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "AI Customer Support Agent"
    app_env: str = "development"
    database_url: str = "sqlite:///./support.db"
    cors_origins: str = "http://localhost:3000,http://localhost:5173"
    llm_api_key: str = ""
    llm_base_url: str = "https://api.openai.com/v1"
    llm_model: str = "gpt-4o-mini"
    retrieval_min_score: int = 1
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()
