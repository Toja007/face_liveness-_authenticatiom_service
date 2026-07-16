from fastapi import Request
from fastapi.responses import JSONResponse

from .base import FaceAuthException


def register_exception_handlers(app):

    @app.exception_handler(FaceAuthException)
    async def faceauth_exception_handler(
        request: Request,
        exc: FaceAuthException,
    ):
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "error": exc.__class__.__name__,
                "message": str(exc),
            },
        )

    @app.exception_handler(Exception)
    async def generic_exception_handler(
        request: Request,
        exc: Exception,
    ):
        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "error": "InternalServerError",
                "message": "An unexpected error occurred.",
            },
        )