from app.services.crop_service import CropService
from app.services.detection_service import DetectionService
from app.services.embedding_service import EmbeddingService
from app.services.liveness_service import LivenessService
from app.services.quality_service import QualityService


class FacePipeline:

    def __init__(self):

        self.detector = DetectionService()
        self.cropper = CropService()
        self.quality = QualityService()
        self.liveness = LivenessService()
        self.embedding = EmbeddingService()

    async def process(self, uploaded_file):

        context = await self.detector.detect(uploaded_file)

        context = self.cropper.crop(context)

        context = self.quality.evaluate(context)

        context = self.liveness.evaluate(context)

        context = self.embedding.extract(context)

        return context