import torch

from app.core.device import DeviceManager


def test_device():

    device = DeviceManager.get_device()

    assert device.type in [
        "cpu",
        "cuda"
    ]