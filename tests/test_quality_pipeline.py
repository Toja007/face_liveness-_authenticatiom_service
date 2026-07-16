from pathlib import Path

import cv2

from app.domain.pipeline import PipelineContext
from app.engines.retinaface_engine import RetinaFaceEngine
from app.services.crop_service import CropService
from app.services.quality_service import QualityService


BASE_DIR = Path(__file__).resolve().parent.parent
IMAGE_PATH = BASE_DIR / "tests" / "asssets" / "selfie2.jpeg"


def test_quality_pipeline():
    """
    Tests the complete pipeline:

    Image
        ↓
    Detection
        ↓
    Face Crop
        ↓
    Quality Evaluation
    """

    # Load image
    image = cv2.imread(str(IMAGE_PATH))

    assert image is not None, "Failed to load test image."

    # Create pipeline context
    context = PipelineContext(image=image)

    # Step 1: Face Detection
    detector = RetinaFaceEngine()
    context.detection = detector.detect(context.image)

    assert context.detection.success
    assert len(context.detection.faces) == 1

    # Step 2: Crop Face
    crop_service = CropService()
    context = crop_service.crop(context)

    assert context.face_crop is not None
    assert context.face_crop.size > 0

    # Step 3: Evaluate Image Quality
    quality_service = QualityService()
    context = quality_service.evaluate(context)

    assert context.quality is not None
    assert context.quality.blur > 0
    assert context.quality.brightness > 0

    print("\n========== QUALITY RESULT ==========")
    print(context.quality)
    print("====================================")