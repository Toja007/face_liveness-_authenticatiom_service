from pathlib import Path

import torch

from app.models.anti_spoof.model_lib.MiniFASNet import (
    MiniFASNetV1,
    MiniFASNetV2,
    MiniFASNetV1SE,
    MiniFASNetV2SE,
)

from app.models.anti_spoof.utility import (
    parse_model_name,
    get_kernel,
)

MODEL_MAPPING = {
    "MiniFASNetV1": MiniFASNetV1,
    "MiniFASNetV2": MiniFASNetV2,
    "MiniFASNetV1SE": MiniFASNetV1SE,
    "MiniFASNetV2SE": MiniFASNetV2SE,
}


class ModelManager:

    def __init__(self, device="cpu"):

        self.device = torch.device(device)

        self.models = {}

    def load_antispoof_model(self, model_path):

        model_path = str(model_path)

        if model_path in self.models:
            print(f"[CACHE HIT] {Path(model_path).name}")
            return self.models[model_path]

        model_name = Path(model_path).name

        h_input, w_input, model_type, _ = parse_model_name(model_name)

        kernel = get_kernel(h_input, w_input)

        model = MODEL_MAPPING[model_type](
            conv6_kernel=kernel
        ).to(self.device)

        state_dict = torch.load(
            model_path,
            map_location=self.device,
        )

        if next(iter(state_dict)).startswith("module."):

            state_dict = {
                k[7:]: v
                for k, v in state_dict.items()
            }

        model.load_state_dict(state_dict)

        print(f"[MODEL LOADED] {Path(model_path).name}")

        model.eval()

        self.models[model_path] = model

        return model