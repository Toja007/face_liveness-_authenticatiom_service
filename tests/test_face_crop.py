from pathlib import Path

import cv2

from app.engines.retinaface_engine import RetinaFaceEngine
from app.utils.face_crop import crop_face


BASE_DIR = Path(__file__).resolve().parent.parent

IMAGE = BASE_DIR / "tests" / "asssets" / "selfie1.jpeg"


def test_crop():

    image = cv2.imread(str(IMAGE))

    engine = RetinaFaceEngine()

    detection = engine.detect(image)

    face = detection.faces[0]

    cropped = crop_face(image, face)

    assert cropped is not None

    assert cropped.size > 0