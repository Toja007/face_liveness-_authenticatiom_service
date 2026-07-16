from app.quality.blur import blur_score
from app.quality.brightness import brightness_score


class QualityEngine:
    """
    Performs image quality measurements only.
    No business logic here.
    """

    def evaluate(self, image):

        blur = blur_score(image)

        brightness = brightness_score(image)

        return {
            "blur": blur,
            "brightness": brightness,
        }