from app.core.logger import logger
from app.database.database import Base, engine

# Import all models before creating tables
from app.models import Claim, Customer, Policy


def initialize_database():
    logger.info("Creating database tables...")

    Base.metadata.create_all(bind=engine)

    logger.info("Database initialization completed.")


# from app.core.logger import logger


# def initialize_database():
#     """
#     Placeholder for startup initialization.

#     Database schema is managed by Alembic migrations.
#     """
#     logger.info("Database initialization completed.")
