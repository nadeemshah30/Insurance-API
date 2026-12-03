import time

from starlette.middleware.base import BaseHTTPMiddleware

from app.core.logger import logger


class LoggingMiddleware(BaseHTTPMiddleware):

    async def dispatch(
        self,
        request,
        call_next,
    ):

        start_time = time.time()

        logger.info(f"Request Started | " f"{request.method} " f"{request.url.path}")

        try:
            response = await call_next(request)

        except Exception:
            logger.exception("Unhandled Exception")

            raise

        process_time = round(
            time.time() - start_time,
            4,
        )

        logger.info(
            f"Request Completed | "
            f"{request.method} "
            f"{request.url.path} "
            f"| Status : {response.status_code} "
            f"| Time : {process_time}s"
        )

        response.headers["X-Process-Time"] = str(process_time)

        return response
