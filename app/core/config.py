from pydantic import BaseModel


class Settings(BaseModel):
    APP_NAME: str = "Insurance Claims API"
    APP_VERSION: str = "1.0.0"
    APP_DESCRIPTION: str = (
        "REST API for managing customers, policies, and insurance claims."
    )

    DATABASE_URL: str = "sqlite:///database/insurance_claims.db"

    LOG_LEVEL: str = "INFO"


settings = Settings()
