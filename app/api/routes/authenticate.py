from fastapi import APIRouter, UploadFile, File, Form, Depends

from sqlalchemy.orm import Session

from app.database.session import SessionLocal
from app.repositories.postgres_embedding_repository import (
    PostgresEmbeddingRepository,
)

from app.services.authentication_service import AuthenticationService
from app.services.verification_service import VerificationService
from app.services.authentication.orchestrator import AuthenticationOrchestrator

router = APIRouter()


def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


@router.post("/authenticate")
async def authenticate(
    user_id: str = Form(...),
    selfie: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    print("Authentication request received")

    # Run the face pipeline
    context = await AuthenticationOrchestrator().process(
        selfie
    )

    # Database repository
    repository = PostgresEmbeddingRepository(db)

    # Verification service
    verifier = VerificationService()

    # Authentication service
    service = AuthenticationService(
        repository,
        verifier,
    )

    # Authenticate
    context = service.authenticate(
        user_id,
        context,
    )

    return {
        "authenticated": context.verification.matched,
        "similarity": context.verification.similarity,
    }