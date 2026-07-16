import cv2
import numpy as np
import torch


def preprocess(face):

    face = cv2.cvtColor(
        face,
        cv2.COLOR_BGR2RGB
    )

    face = cv2.resize(
        face,
        (80, 80)
    )

    face = face.astype(
        np.float32
    ) / 255.0

    face = (
        face - 0.5
    ) / 0.5

    face = np.transpose(
        face,
        (2, 0, 1)
    )

    face = np.expand_dims(
        face,
        axis=0
    )

    return torch.tensor(
        face,
        dtype=torch.float32
    )