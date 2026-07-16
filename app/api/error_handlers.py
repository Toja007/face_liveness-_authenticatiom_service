from fastapi import HTTPException

from app.exceptions.face_detection import (
    NoFaceDetectedError,
    MultipleFacesDetectedError,
)

from app.exceptions.quality import (
    ImageQualityError,
)

from app.exceptions.liveness import (
    SpoofDetectedError,
)


def handle_pipeline_exception(exc):

    if isinstance(exc, NoFaceDetectedError):
        raise HTTPException(
            status_code=400,
            detail="No face detected."
        )

    if isinstance(exc, MultipleFacesDetectedError):
        raise HTTPException(
            status_code=400,
            detail="Multiple faces detected."
        )

    if isinstance(exc, ImageQualityError):
        raise HTTPException(
            status_code=422,
            detail="Poor image quality."
        )

    if isinstance(exc, SpoofDetectedError):
        raise HTTPException(
            status_code=403,
            detail="Spoof attack detected."
        )

    raise exc