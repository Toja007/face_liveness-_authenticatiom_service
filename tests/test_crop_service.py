from pathlib import Path

import cv2

from app.domain.pipeline import PipelineContext
from app.engines.retinaface_engine import RetinaFaceEngine
from app.services.crop_service import CropService


BASE_DIR = Path(__file__).resolve().parent.parent

IMAGE_PATH = (
    BASE_DIR / "tests" / "asssets" / "selfie1.jpeg"
)


def test_crop_service():

    image = cv2.imread(str(IMAGE_PATH))

    detector = RetinaFaceEngine()

    detection = detector.detect(image)

    context = PipelineContext(
        image=image,
        detection=detection
    )

    cropper = CropService()

    context = cropper.crop(context)

    assert context.face_crop is not None

    assert context.face_crop.size > 0