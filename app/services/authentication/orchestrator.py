from app.services.face_pipeline import FacePipeline


class AuthenticationOrchestrator:

    def __init__(self):

        self.pipeline = FacePipeline()


    async def process(self, uploaded_file):

        # Step 1
        context = await self.pipeline.process(uploaded_file)

        return context