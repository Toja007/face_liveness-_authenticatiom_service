from app.repositories.base import FaceRepository


class MemoryFaceRepository(FaceRepository):

    def __init__(self):

        self.database = {}

    def save(
        self,
        user_id,
        embedding,
    ):

        self.database[user_id] = embedding

    def get(self, user_id):

        return self.database.get(user_id)

    def all(self):

        return self.database