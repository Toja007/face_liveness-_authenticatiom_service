import cv2


def blur_score(image):
    """
    Returns the variance of the Laplacian.
    Higher values indicate a sharper image.
    """

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    return float(
        cv2.Laplacian(gray, cv2.CV_64F).var()
    )