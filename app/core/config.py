from mlflow.environment_variables import MLFLOW_TRACKING_URI
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from typing import Literal


class Settings(BaseSettings):
    APP_NAME: str = "AutoGuide"
    APP_ENV: Literal['dev', 'prod'] = 'dev'
    LOG_LEVEL: str = 'INFO'

    MLFLOW_TRACKING_URI: str = Field("http://localhost:5000", description="URI for MLflow tracking server")
    MLFLOW_EXPERIMENT_NAME: str = "car_diagnosis_experiment"

    MODEL_ENDPOINT: str = "http://localhost:1234/v1"
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()