from dataclasses import dataclass
from typing import Tuple,List,Optional
import numpy as np


@dataclass
class Landmark:
    x: float
    y: float


@dataclass
class BoundingBox:
    x1: float
    y1: float
    x2: float
    y2: float


@dataclass
class DetectedFace:

    confidence: float

    bbox: BoundingBox

    left_eye: Landmark

    right_eye: Landmark

    nose: Landmark

    mouth_left: Landmark

    mouth_right: Landmark

    embedding: Optional[np.ndarray] = None


from typing import List


@dataclass
class DetectionResult:

    success: bool

    faces: List[DetectedFace]