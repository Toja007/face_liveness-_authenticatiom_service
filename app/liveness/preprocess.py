import cv2
import numpy as np
import torch

from app.config.liveness import INPUT_SIZE


def preprocess(face):

    image = cv2.resize(face, INPUT_SIZE)

    image = image.astype(np.float32)

    image /= 255.0

    image = image.transpose(2, 0, 1)

    tensor = torch.from_numpy(image)

    tensor = tensor.unsqueeze(0)

    return tensor