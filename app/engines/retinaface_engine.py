from app.models.model_manager import ModelManager
from app.domain.face import ( DetectionResult, DetectedFace, BoundingBox, Landmark )

class RetinaFaceEngine:
    def __init__(self):
        self.app = ModelManager.get_face_analysis()
        
    def detect(self, image):
        faces = self.app.get(image)
        detected_faces = []
        
        for face in faces:
            detected_faces.append(
                DetectedFace(
                    embedding=face.embedding,
                    confidence=float(face.det_score),
                    bbox=BoundingBox(
                        x1=float(face.bbox[0]),
                        y1=float(face.bbox[1]),
                        x2=float(face.bbox[2]),
                        y2=float(face.bbox[3]),
                    ),
                    left_eye=Landmark(
                        x=float(face.kps[0][0]), 
                        y=float(face.kps[0][1])
                    ),
                    right_eye=Landmark(
                        x=float(face.kps[1][0]), 
                        y=float(face.kps[1][1])
                    ),
                    nose=Landmark(
                        x=float(face.kps[2][0]), 
                        y=float(face.kps[2][1])
                    ),
                    mouth_left=Landmark(
                        x=float(face.kps[3][0]), 
                        y=float(face.kps[3][1])
                    ),
                    mouth_right=Landmark(
                        x=float(face.kps[4][0]), 
                        y=float(face.kps[4][1])
                    )
                )
            )
        return DetectionResult(
            success=True,
            faces=detected_faces
        )
