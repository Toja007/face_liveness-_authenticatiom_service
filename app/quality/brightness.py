import cv2
import numpy as np


def brightness_score(image):
    """
    Returns the average brightness of the image.
    """

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    return float(np.mean(gray))