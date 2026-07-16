from pydantic import BaseModel
from typing import List


class Landmark(BaseModel):
    x: float
    y: float


class BoundingBox(BaseModel):
    x1: float
    y1: float
    x2: float
    y2: float


class FaceDetection(BaseModel):

    confidence: float

    bbox: BoundingBox

    left_eye: Landmark

    right_eye: Landmark

    nose: Landmark

    mouth_left: Landmark

    mouth_right: Landmark


class DetectionResponse(BaseModel):

    success: bool

    faces_detected: int

    faces: List[FaceDetection]