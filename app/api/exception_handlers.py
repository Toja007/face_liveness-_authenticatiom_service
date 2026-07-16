from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.exceptions.face_detection import (
    NoFaceDetectedError,
    MultipleFacesDetectedError,
)

from app.exceptions.liveness import (
    SpoofDetectedError,
)

from app.exceptions.quality import (
    LowQualityImageError,
)

from app.exceptions.verification import (
    FaceMismatchError,
)


def register_exception_handlers(app: FastAPI):

    @app.exception_handler(NoFaceDetectedError)
    async def no_face_handler(
        request: Request,
        exc: NoFaceDetectedError,
    ):
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "error": {
                    "code": "NO_FACE_DETECTED",
                    "message": str(exc),
                },
            },
        )

    @app.exception_handler(MultipleFacesDetectedError)
    async def multiple_faces_handler(
        request: Request,
        exc: MultipleFacesDetectedError,
    ):
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "error": {
                    "code": "MULTIPLE_FACES_DETECTED",
                    "message": str(exc),
                },
            },
        )

    @app.exception_handler(SpoofDetectedError)
    async def spoof_handler(
        request: Request,
        exc: SpoofDetectedError,
    ):
        return JSONResponse(
            status_code=403,
            content={
                "success": False,
                "error": {
                    "code": "SPOOF_DETECTED",
                    "message": str(exc),
                },
            },
        )

    @app.exception_handler(LowQualityImageError)
    async def quality_handler(
        request: Request,
        exc: LowQualityImageError,
    ):
        return JSONResponse(
            status_code=422,
            content={
                "success": False,
                "error": {
                    "code": "LOW_QUALITY_IMAGE",
                    "message": str(exc),
                },
            },
        )

    @app.exception_handler(FaceMismatchError)
    async def verification_handler(
        request: Request,
        exc: FaceMismatchError,
    ):
        return JSONResponse(
            status_code=401,
            content={
                "success": False,
                "error": {
                    "code": "FACE_MISMATCH",
                    "message": str(exc),
                },
            },
        )
    
    @app.exception_handler(Exception)
    async def generic_exception_handler(request: Request, exc: Exception):
        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "error": {
                    "code": "INTERNAL_SERVER_ERROR",
                    "message": "An unexpected error occurred.",
                },
            },
        )