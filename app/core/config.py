from pathlib import Path
from typing import Literal

from pydantic import BaseModel
from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)

LogLevel = Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]


class DirConfig(BaseModel):
    base: Path = Path(__file__).resolve().parent.parent.parent
    app: Path = Path(__file__).resolve().parent.parent
    logs: Path = app / "logs"


class LoggerConfig(BaseModel):
    format: str = "[%(asctime)s.%(msecs)03d] %(module)10s:%(lineno)-3d %(levelname)-7s - %(message)s"  # noqa: E501
    console_log_level: LogLevel = "INFO"
    file_log_level: LogLevel = "WARNING"
    date_format: str = "%Y-%m-%d %H:%M:%S"


class RunConfig(BaseModel):
    host: str = "127.0.0.1"
    port: int = 8000


class Settings(BaseSettings):
    dir: DirConfig = DirConfig()
    logger: LoggerConfig = LoggerConfig()
    run: RunConfig = RunConfig()

    model_config = SettingsConfigDict(
        env_file=(".env.template", ".env"),
        case_sensitive=False,
        env_nested_delimiter="__",
        env_prefix="APP_CONFIG__",
    )


settings = Settings()
