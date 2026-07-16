from app.config.thresholds import (
    MIN_BRIGHTNESS,
    MAX_BRIGHTNESS,
    MIN_BLUR_SCORE,
)

from app.domain.quality import QualityResult
from app.engines.quality_engine import QualityEngine
from app.exceptions.quality import ImageQualityError


class QualityService:

    def __init__(self):
        self.engine = QualityEngine()

    def evaluate(self, context):

        metrics = self.engine.evaluate(
            context.face_crop
        )

        blur = float(metrics["blur"])
        brightness = float(metrics["brightness"])

        blur_passed = bool(
            blur >= MIN_BLUR_SCORE
        )

        brightness_passed = bool(
            MIN_BRIGHTNESS
            <= brightness
            <= MAX_BRIGHTNESS
        )

        context.quality = QualityResult(
            passed=bool(
                blur_passed
                and brightness_passed
            ),
            blur=blur,
            brightness=brightness,
            blur_passed=blur_passed,
            brightness_passed=brightness_passed
        )

        if not context.quality.passed:
            raise ImageQualityError(
                "Image quality is too poor."
            )

        return context