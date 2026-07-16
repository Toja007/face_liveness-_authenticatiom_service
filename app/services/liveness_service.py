from app.domain.liveness import LivenessResult
from app.engines.liveness_engine import LivenessEngine
from app.exceptions.liveness import SpoofDetectedError


class LivenessService:

    def __init__(self):

        self.engine = LivenessEngine()

    def evaluate(self, context):

        face = context.detection.faces[0]

        bbox = face.bbox

        result = self.engine.evaluate(
            image=context.image,
            bbox=bbox,
        )

        context.liveness = LivenessResult(
            passed=result["is_live"],
            confidence=result["confidence"],
            label=result["label"],
        )

        if not context.liveness.passed:
            raise SpoofDetectedError(
                "Spoof attack detected."
            )

        return context