from app.quality.blur import blur_score
from app.quality.brightness import brightness_score


class QualityAssessment:

    def evaluate(self, image):

        blur = blur_score(image)

        brightness = brightness_score(image)

        report = {
            "blur": blur,
            "brightness": brightness
        }

        return report