from dataclasses import dataclass
from typing import Optional

import numpy as np

from app.domain.face import DetectionResult
from app.domain.quality import QualityResult
from app.domain.authentication import LivenessResult
from app.domain.embedding import EmbeddingResult
from app.domain.verification import VerificationResult


@dataclass
class PipelineContext:

    image: Optional[np.ndarray] = None

    face_crop: Optional[np.ndarray] = None

    detection: Optional[DetectionResult] = None

    quality: Optional[QualityResult] = None

    verification: Optional[VerificationResult] = None

    liveness: Optional[LivenessResult] = None

    embedding: Optional[EmbeddingResult] = None