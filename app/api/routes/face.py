from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.authentication.orchestrator import (
    AuthenticationOrchestrator,
)

from app.exceptions.face_detection import (
    NoFaceDetectedError,
    MultipleFacesDetectedError,
)

from app.exceptions.quality import (
    ImageQualityError,
)

from app.api.error_handlers import handle_pipeline_exception

from app.exceptions.liveness import SpoofDetectedError

from app.services.registration_service import RegistrationService

from app.services.verification_service import VerificationService

verification = VerificationService()

registration = RegistrationService()

router = APIRouter()

orchestrator = AuthenticationOrchestrator()


@router.post("/detect")
async def detect(file: UploadFile = File(...)):

    try:

        context = await orchestrator.process(file)

        return {

            "success": True,

            "quality": context.quality,

            "detection": context.detection,

            "liveness": context.liveness,

        }

    except Exception as exc:

        handle_pipeline_exception(exc)

@router.post("/register")
async def register(
    user_id: str,
    file: UploadFile = File(...)
):

    try:

        context = await orchestrator.process(file)

        return registration.register(
            context,
            user_id,
        )

    except Exception as exc:

        handle_pipeline_exception(exc)


@router.post("/verify")
async def verify(
    user_id: str,
    file: UploadFile = File(...)
):

    try:

        context = await orchestrator.process(file)

        return verification.verify(
            context,
            user_id,
        )

    except Exception as exc:

        handle_pipeline_exception(exc)

