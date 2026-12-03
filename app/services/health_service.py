from datetime import datetime

from sqlalchemy import text
from sqlalchemy.orm import Session


class HealthService:

    application_start_time = datetime.now()

    @staticmethod
    def get_health(
        db: Session,
    ):

        try:
            db.execute(text("SELECT 1"))
            database = "connected"

        except Exception:
            database = "disconnected"

        uptime = datetime.now() - HealthService.application_start_time

        total_seconds = int(uptime.total_seconds())

        hours = total_seconds // 3600

        minutes = (total_seconds % 3600) // 60

        return {
            "status": "healthy",
            "database": database,
            "uptime": f"{hours}h {minutes}m",
        }
