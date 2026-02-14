# app/config.py

import os
from platform import node

from pydantic import Field
from pydantic_settings import BaseSettings

DEV_HOSTS = ["localhost", "127.0.0.1", "ADMIN","DESKTOP-4MK33TP","DESKTOP-T3OSNF8", "MacBook-Pro.local","MacBookPro.localdomain"]

ENV = node()
print(f"ENV: {ENV}")
class Settings(BaseSettings):
    DATABASE_URL: str = Field(..., env="DATABASE_URL")
    SECRET_KEY: str = Field(..., env="SECRET_KEY")
    REFRESH_SECRET_KEY: str = Field(..., env="REFRESH_SECRET_KEY")
    ALGORITHM: str = Field(..., env="ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(..., env="ACCESS_TOKEN_EXPIRE_MINUTES")
    REFRESH_TOKEN_EXPIRE_MINUTES: int = Field(..., env="REFRESH_TOKEN_EXPIRE_MINUTES")
    FROM_EMAIL: str = Field(..., env="FROM_EMAIL")
    PASSWORD: str = Field(..., env="PASSWORD")
    SMTP_HOST: str = Field(..., env="SMTP_HOST")
    SMTP_PORT: int = Field(..., env="SMTP_PORT")

    class Config:
        if ENV in DEV_HOSTS:
            print("USING DEV ENVIRONMENT")
            env_file = ".env.dev"
        else:
            print("USING NON DEV ENVIRONMENT")
            env_file = ".env.live"
        extra = 'ignore'

# Instance of settings that can be used throughout the application
settings = Settings()
