from app.exceptions.registration import (
    UserAlreadyExistsError,
)


class RegistrationService:

    def __init__(self, repository):

        self.repository = repository

    def register(
        self,
        user_id,
        context,
    ):

        if self.repository.exists(user_id):

            raise UserAlreadyExistsError(
                "User already exists."
            )

        self.repository.save(
            user_id,
            context.embedding.vector,
        )

        return context