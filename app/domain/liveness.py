from dataclasses import dataclass


@dataclass
class LivenessResult:

    passed: bool

    confidence: float

    label: int