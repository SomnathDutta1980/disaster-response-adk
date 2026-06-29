from pydantic_settings import BaseSettings
class Settings(BaseSettings):
    APP_NAME="Disaster Response ADK"
    DATABASE_URL="sqlite:///disaster.db"
    SECRET_KEY="change-me"
settings=Settings()
