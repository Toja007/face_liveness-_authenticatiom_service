from pydantic import BaseModel


class QualityChecks(BaseModel):

    brightness: float

    blur: float

    face_detected: bool

    single_face: bool

    centered: bool

    face_size: float


class QualityResponse(BaseModel):

    quality_passed: bool

    checks: QualityChecks