# -*- coding: utf-8 -*-
# @Time : 20-6-9 上午10:20
# @Author : zhuying
# @Company : Minivision
# @File : anti_spoof_predict.py
# @Software : PyCharm

import os
import cv2
import math
import torch
import numpy as np
import torch.nn.functional as F

from app.core.dependencies import model_manager


from app.models.anti_spoof.model_lib.MiniFASNet import (
    MiniFASNetV1,
    MiniFASNetV2,
    MiniFASNetV1SE,
    MiniFASNetV2SE,
)
from app.models.anti_spoof.data_io import transform as trans
from app.models.anti_spoof.utility import (
    get_kernel,
    parse_model_name,
)

MODEL_MAPPING = {
    'MiniFASNetV1': MiniFASNetV1,
    'MiniFASNetV2': MiniFASNetV2,
    'MiniFASNetV1SE':MiniFASNetV1SE,
    'MiniFASNetV2SE':MiniFASNetV2SE
}





class AntiSpoofPredict:
    def __init__(self, device_id: int = 0):
        super().__init__()

        if torch.cuda.is_available():
            self.device = torch.device(f"cuda:{device_id}")
        else:
            self.device = torch.device("cpu")
        

    

    def predict(self, image, bbox, model_path, cropper):
        """
        Predict whether the face is live or spoof.

        Args:
            img: Original BGR image (numpy array)
            bbox: BoundingBox dataclass or [x1, y1, x2, y2]
            model_path: Path to .pth model
            cropper: CropImage instance
        """

        print("Image dtype:", image.dtype)
        print("Image shape:", image.shape)

        print("Pixel [0,0]:", image[0,0])
        print("Pixel [200,200]:", image[200,200])
        print("Pixel [500,300]:", image[500,300])

        # Load model
        model = model_manager.load_antispoof_model(model_path)

        # Read model input size
        h_input, w_input, _, scale = parse_model_name(
            os.path.basename(model_path)
        )

        print("=" * 60)
        print("Model:", os.path.basename(model_path))
        print("Input size:", h_input, "x", w_input)
        #print("Kernel:", self.kernel_size)

        # Convert BoundingBox dataclass -> CropImage format
        # Print the original bounding box
        print("=" * 60)
        print("Original bbox object:")

        if hasattr(bbox, "x1"):
            print(f"x1 = {bbox.x1}")
            print(f"y1 = {bbox.y1}")
            print(f"x2 = {bbox.x2}")
            print(f"y2 = {bbox.y2}")

            crop_bbox = [
                bbox.x1,
                bbox.y1,
                bbox.x2 - bbox.x1,
                bbox.y2 - bbox.y1,
            ]

            print(f"Converted crop bbox = {crop_bbox}")

        else:
            print(bbox)
            crop_bbox = bbox

        # Draw the bounding box on the original image
        debug = image.copy()

        x = int(crop_bbox[0])
        y = int(crop_bbox[1])
        w = int(crop_bbox[2])
        h = int(crop_bbox[3])

        print(f"Rectangle: ({x}, {y}) -> ({x+w}, {y+h})")

        cv2.rectangle(
            debug,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        cv2.imwrite("debug_bbox.jpg", debug)

        print("Saved debug_bbox.jpg")

        # Crop face patch
        img = cropper.crop(
            org_img=image,
            bbox=crop_bbox,
            scale=scale,
            out_w=w_input,
            out_h=h_input,
            crop=True,
        )

        cv2.imwrite("patch_before_tensor.jpg", img)

        cv2.imwrite("debug_patch.jpg", img)

        

        # Tensor transform
        test_transform = trans.Compose([
            trans.ToTensor(),
        ])

        img = test_transform(img)

        

        img = img.unsqueeze(0).to(self.device)

        

        #self.model.eval()

        
        with torch.no_grad():
            result = model(img)

           

            result = F.softmax(result, dim=1)

           

            result = result.cpu().numpy()
        
        return result

        











