from app.repositories.embedding_repository import EmbeddingRepository

from app.services.verification_service import VerificationService

from app.exceptions.verification import FaceVerificationError


class AuthenticationService:

    def __init__(
        self,
        repository: EmbeddingRepository,
        verifier: VerificationService,
    ):

        self.repository = repository
        self.verifier = verifier

    def authenticate(
        self,
        user_id: str,
        context,
    ):

        enrolled_embedding = self.repository.load(
            user_id
        )

        if enrolled_embedding is None:

            raise FaceVerificationError(
                f"No enrolled face for '{user_id}'."
            )

        context = self.verifier.verify(
            context,
            enrolled_embedding
        )

        return context