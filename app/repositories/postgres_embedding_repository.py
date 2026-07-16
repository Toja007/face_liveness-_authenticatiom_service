from sqlalchemy.orm import Session
import numpy as np

from app.database.models import UserEmbedding


class PostgresEmbeddingRepository:

    def __init__(self, session: Session):
        self.session = session

    def save(self, user_id, embedding):

        print("creating object")

        obj = UserEmbedding(
            user_id=user_id,
            embedding=embedding.tolist(),
        )

        print("Calling merge")

        self.session.merge(obj)

        print("Calling commit")


        self.session.commit()

        print("commit finished")

    def load(self, user_id):

        obj = self.session.get(
            UserEmbedding,
            user_id,
        )

        if obj is None:
            return None

        return np.array(
            obj.embedding,
            dtype=np.float32,
        )

    def exists(self, user_id):

        print("exists(), started")

        obj = self.session.get(
                UserEmbedding,
                user_id,
        )

        print("query finished")

        print(obj)

        return obj is not None

    def delete(self, user_id):

        obj = self.session.get(
            UserEmbedding,
            user_id,
        )

        if obj:

            self.session.delete(obj)

            self.session.commit()