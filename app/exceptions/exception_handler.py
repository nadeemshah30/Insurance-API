from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import ValidationError

from app.core.logger import logger


def register_exception_handlers(
    app: FastAPI,
):

    # ============================================
    # HTTP Exception
    # ============================================

    @app.exception_handler(HTTPException)
    async def http_exception_handler(
        request: Request,
        exc: HTTPException,
    ):

        logger.error(f"{request.method} " f"{request.url.path} " f"{exc.detail}")

        return JSONResponse(
            status_code=exc.status_code,
            content={
                "error": "HTTPException",
                "message": exc.detail,
            },
        )

    # ============================================
    # Validation Error
    # ============================================

    @app.exception_handler(ValidationError)
    async def validation_exception_handler(
        request: Request,
        exc: ValidationError,
    ):

        logger.error(exc.errors())

        return JSONResponse(
            status_code=422,
            content={
                "error": "ValidationError",
                "message": exc.errors(),
            },
        )

    # ============================================
    # Generic Exception
    # ============================================

    @app.exception_handler(Exception)
    async def generic_exception_handler(
        request: Request,
        exc: Exception,
    ):

        logger.exception(exc)

        return JSONResponse(
            status_code=500,
            content={
                "error": "InternalServerError",
                "message": "Something went wrong.",
            },
        )
