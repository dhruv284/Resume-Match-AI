from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "ResumeMatch AI"
    app_version: str
    database_url: str
    jwt_secret_key: str
    llm_provider: str

    class Config:
        env_file = ".env"

settings = Settings()