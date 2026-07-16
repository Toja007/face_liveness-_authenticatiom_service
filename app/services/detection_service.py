from app.domain.pipeline import PipelineContext
from app.engines.retinaface_engine import RetinaFaceEngine
from app.utils.image import read_image


class DetectionService:

    def __init__(self):
        self.detector = RetinaFaceEngine()

    async def detect(self, uploaded_file):

        image = read_image(
            await uploaded_file.read()
        )

        detection = self.detector.detect(image)

        return PipelineContext(
            image=image,
            detection=detection
        )