from app.domain.embedding import EmbeddingResult
#from app.engines.embedding_engine import EmbeddingEngine
from app.exceptions.embedding import EmbeddingError


class EmbeddingService:


    def extract(self, context):

        face = context.detection.faces[0]

        if face.embedding is None:
            raise EmbeddingError(
                "Failed to extract face embedding."
            )

        context.embedding = EmbeddingResult(
            vector=face.embedding
        )

        return context