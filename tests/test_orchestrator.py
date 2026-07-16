from pathlib import Path

import pytest
from fastapi import UploadFile

from app.services.authentication.orchestrator import AuthenticationOrchestrator


BASE_DIR = Path(__file__).resolve().parent.parent
IMAGE_PATH = BASE_DIR / "tests" / "asssets" / "selfie1.jpeg"


@pytest.mark.anyio
async def test_orchestrator():

    with open(IMAGE_PATH, "rb") as f:

        upload = UploadFile(
            filename="selfie1.jpeg",
            file=f
        )

        orchestrator = AuthenticationOrchestrator()

        context = await orchestrator.process(upload)

        assert context.detection.success
        assert context.face_crop is not None
        assert context.quality is not None