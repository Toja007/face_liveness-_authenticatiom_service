from pathlib import Path

import torch
from insightface.app import FaceAnalysis

from app.models.anti_spoof.anti_spoof_predict import AntiSpoofPredict


class ModelManager:
    """
    Central registry for all AI models.

    Every model is loaded only once and shared
    throughout the application.
    """

    _face_analysis = None
    _anti_spoof = None

    @classmethod
    def get_face_analysis(cls):

        if cls._face_analysis is None:

            print("Loading InsightFace...")

            providers = (
                ["CUDAExecutionProvider", "CPUExecutionProvider"]
                if torch.cuda.is_available()
                else ["CPUExecutionProvider"]
            )

            cls._face_analysis = FaceAnalysis(
                name="buffalo_l",
                providers=providers,
            )

            cls._face_analysis.prepare(
                ctx_id=0 if torch.cuda.is_available() else -1,
                det_size=(640, 640),
            )

        return cls._face_analysis

    @classmethod
    def get_anti_spoof(cls):

        if cls._anti_spoof is None:

            print("Loading MiniFASNet...")

            predictor = AntiSpoofPredict(device_id=0)

            model_path = (
                Path(__file__).parent.parent
                / "models"
                / "anti_spoof"
                / "resources"
                / "anti_spoof_models"
                / "2.7_80x80_MiniFASNetV2.pth"
            )

            predictor.load_model(str(model_path))

            cls._anti_spoof = predictor

        return cls._anti_spoof