from pathlib import Path

import cv2

from app.domain.pipeline import PipelineContext
from app.engines.retinaface_engine import RetinaFaceEngine
from app.services.crop_service import CropService
from app.services.quality_service import QualityService


BASE_DIR = Path(__file__).resolve().parent.parent
IMAGE_PATH = BASE_DIR / "tests" / "asssets" / "selfie2.jpeg"


def test_quality():

    image = cv2.imread(str(IMAGE_PATH))

    assert image is not None

    detector = RetinaFaceEngine()
    detection = detector.detect(image)

    context = PipelineContext(
        image=image,
        detection=detection
    )

    cropper = CropService()
    context = cropper.crop(context)

    service = QualityService()
    context = service.evaluate(context)

    assert context.quality is not None
    assert context.quality.blur > 0
    assert context.quality.brightness > 0