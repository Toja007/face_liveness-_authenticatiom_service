from app.database.base import Base
from app.database.session import engine

# Import models so SQLAlchemy knows about them
from app.database.models import UserEmbedding

print("Creating tables...")

Base.metadata.create_all(bind=engine)

print("Done!")