from app.models.model_manager import ModelManager


def test_singleton():

    model1 = ModelManager.get_face_analysis()

    model2 = ModelManager.get_face_analysis()

    assert model1 is model2