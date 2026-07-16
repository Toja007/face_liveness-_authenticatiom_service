import cv2

from app.preprocessing.liveness import preprocess


def test_preprocessing():

    image = cv2.imread(
        r"C:\Users\GIGABYTE\OneDrive\Desktop\face-auth-service\tests\asssets\selfie2.jpeg"
    )

    tensor = preprocess(image)

    assert tensor.shape == (
        1,
        3,
        80,
        80
    )