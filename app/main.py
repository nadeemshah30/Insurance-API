from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.claims import router as claims_router
from app.api.customer import router as customers_router
from app.api.health import router as health_router
from app.api.reports import router as reports_router
from app.api.upload import router as upload_router
from app.core.config import settings
from app.core.logger import logger
from app.database.database import Base, engine
from app.database.init_db import initialize_database
from app.exceptions.exception_handler import register_exception_handlers
from app.middleware.logging_middleware import LoggingMiddleware


@asynccontextmanager
async def lifespan(app: FastAPI):

    logger.info("Application startup initiated....")

    Base.metadata.create_all(bind=engine)

    logger.info("Database initialization completed.")

    yield

    logger.info("Application shutdown completed.")


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description=settings.APP_DESCRIPTION,
)

# Register Global Exception Handlers
register_exception_handlers(app)

# Register Logging Middleware
app.add_middleware(LoggingMiddleware)


@app.on_event("startup")
def startup_event():
    logger.info("Application startup initiated.")
    initialize_database()

#Testing fastapi connection

# @app.get("/")
# def root():
#     logger.info("Root endpoint accessed.")

#     return {
#         "message": "Welcome to the Insurance Claims API",
#         "version": settings.APP_VERSION,
#         "status": "Running",
#     }


app.include_router(health_router)
app.include_router(upload_router)
app.include_router(claims_router)
app.include_router(customers_router)
app.include_router(reports_router)
