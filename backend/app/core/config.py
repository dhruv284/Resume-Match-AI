from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "ResumeMatch AI"
    app_version: str
    database_url: str
    jwt_secret_key: str
    jwt_algorithm: str
    access_token_expire_minutes: int
    llm_provider: str

    class Config:
        env_file = ".env"

settings = Settings()