from app.utils.face_crop import crop_face
from app.exceptions.face_detection import (
    NoFaceDetectedError,
    MultipleFacesDetectedError,
)


class CropService:

    def crop(self, context):

        if len(context.detection.faces) == 0:
            raise NoFaceDetectedError(
                    "No face detected."
                )

        if len(context.detection.faces) > 1:
            raise MultipleFacesDetectedError(
                    "Multiple faces detected."
                )

        face = context.detection.faces[0]

        context.face_crop = crop_face(
            context.image,
            face
        )

        return context