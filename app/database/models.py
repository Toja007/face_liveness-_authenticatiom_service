from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from pgvector.sqlalchemy import Vector
from sqlalchemy import JSON

from app.database.base import Base


class UserEmbedding(Base):

    __tablename__ = "user_embeddings"

    user_id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
    )

    embedding: Mapped[list] = mapped_column(
        JSON
    )