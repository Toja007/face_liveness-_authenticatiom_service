from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.repositories.postgres_embedding_repository import (
    PostgresEmbeddingRepository,
)


def get_repository(
    db: Session = Depends(get_db),
):

    return PostgresEmbeddingRepository(db)