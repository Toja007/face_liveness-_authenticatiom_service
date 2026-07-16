from pathlib import Path


import numpy as np

from app.models.anti_spoof.anti_spoof_predict import (
    AntiSpoofPredict,
)
from app.models.anti_spoof.generate_patches import (
    CropImage,
)



ROOT = Path(__file__).resolve().parent.parent

MODEL_DIR = (
    ROOT
    / "models"
    / "anti_spoof"
    / "resources"
    / "anti_spoof_models"
)


class LivenessEngine:

    def __init__(self):

        self.predictor = AntiSpoofPredict()

        self.cropper = CropImage()

    def evaluate(self, image, bbox):

        prediction = np.zeros((1, 3))

        model_paths = sorted(
            MODEL_DIR.glob("*.pth")
        )

        for model_path in model_paths:

            prediction += self.predictor.predict(
                image,
                bbox,
                str(model_path),
                self.cropper,
            )
            print(model_path.name)

            print(prediction)

        prediction /= len(model_paths)

        print("final prediction:", prediction)
        print("Argmax:", np.argmax(prediction))
        
            

        label = int(np.argmax(prediction))

        confidence = float(
            prediction[0][label]
        )

        return {
            "label": label,
            "confidence": confidence,
            "is_live": label == 1,
        }