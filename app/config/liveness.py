from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = (
    BASE_DIR
    / "models"
    / "mini_fasnet"
    / "weights"
    / "MiniFASNetV2.pth"
)

INPUT_SIZE = (80, 80)

LIVENESS_THRESHOLD = 0.85