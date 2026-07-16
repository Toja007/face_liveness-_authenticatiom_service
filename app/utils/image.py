import cv2
import numpy as np


def read_image(file_bytes):

    image = np.frombuffer(file_bytes, np.uint8)

    image = cv2.imdecode(image, cv2.IMREAD_COLOR)

    return image