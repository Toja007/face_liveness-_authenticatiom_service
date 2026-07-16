from pydantic import BaseModel


class AuthenticationResponse(BaseModel):

    authenticated: bool

    similarity_score: float

    liveness_score: float

    message: str