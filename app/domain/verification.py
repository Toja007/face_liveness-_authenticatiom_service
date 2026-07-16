from dataclasses import dataclass


@dataclass
class VerificationResult:
    """
    Result of comparing two face embeddings.
    """

    matched: bool

    similarity: float