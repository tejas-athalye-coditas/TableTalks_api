from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    ACCESS_SECRET_KEY: str
    ALGORITHM: str
    DB_HOST: str
    DB_NAME: str
    DB_PASS: str
    DB_USER: str

    class Config:
        env_file = ".env"
        case_sensitive = True
        env_file_encoding = "utf-8"


settings = Settings()
