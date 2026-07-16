import cv2

from app.engines.retinaface_engine import RetinaFaceEngine


def test_face_detection():

    engine = RetinaFaceEngine()

    image = cv2.imread(r"C:\Users\GIGABYTE\OneDrive\Desktop\face-auth-service\tests\asssets\selfie1.jpeg")

    result = engine.detect(image)

    assert result.success is True

    assert len(result.faces) == 1