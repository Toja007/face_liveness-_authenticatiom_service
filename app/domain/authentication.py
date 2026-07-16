from dataclasses import dataclass


#@dataclass
#class VerificationResult:

 #   verified: bool

  #  similarity: float


@dataclass
class LivenessResult:

    liveness_score: float

    live: bool


@dataclass
class AuthenticationResult:

    authenticated: bool

    message: str

    similarity_score: float

    liveness_score: float