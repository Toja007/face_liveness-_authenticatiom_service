from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
from fastapi import Form
from fastapi import Depends

from app.api.dependencies import get_repository
from app.repositories.postgres_embedding_repository import (
    PostgresEmbeddingRepository,
)

from app.services.registration_service import RegistrationService
from app.services.authentication.orchestrator import (
    AuthenticationOrchestrator,
)

router = APIRouter()


@router.post("/register")
async def register(
    user_id: str = Form(...),
    selfie: UploadFile = File(...),
    repository: PostgresEmbeddingRepository = Depends(get_repository),
):
    
    print("1. Request received")

    orchestrator = AuthenticationOrchestrator()

    print("2. running Pipeline")

    context = await orchestrator.process(selfie)

    print("3. Pipeline fininshed")

    RegistrationService(repository).register(
        user_id,
        context,
    )

    print("4. Registration finished")

    return {
        "status": "success",
        "user_id": user_id,
    }