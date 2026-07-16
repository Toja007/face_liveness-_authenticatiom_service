import cv2
import numpy as np

from app.domain.face import DetectedFace


def crop_face(
    image: np.ndarray,
    face: DetectedFace,
    padding: int = 20
) -> np.ndarray:
    """
    Crop the detected face with optional padding.
    """

    h, w = image.shape[:2]

    x1 = max(0, int(face.bbox.x1) - padding)
    y1 = max(0, int(face.bbox.y1) - padding)

    x2 = min(w, int(face.bbox.x2) + padding)
    y2 = min(h, int(face.bbox.y2) + padding)

    return image[y1:y2, x1:x2]