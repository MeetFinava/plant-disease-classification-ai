"""Inference with the exported ONNX model."""

import base64
import io
import json
import time
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import onnxruntime
from PIL import Image

from .preprocess import to_model_square

NOT_A_LEAF = "Not_a_leaf"
HEAT_COLOUR = (255, 82, 20)


@dataclass(frozen=True)
class ClassInfo:
    class_id: str
    crop_id: str
    crop: str
    condition: str
    healthy: bool


def describe(class_id: str) -> ClassInfo:
    """Turn a dataset folder name such as ``Corn_(maize)___Common_rust_`` into words."""
    crop_part, condition = class_id.split("___")
    crop_id = crop_part.split("_")[0].split(",")[0].lower()
    crop = "Bell pepper" if crop_id == "pepper" else crop_id.title()
    condition = condition.split(" Gray_leaf_spot")[0].split(" Two-spotted")[0]
    condition = condition.replace("_", " ").strip()
    condition = condition.replace("Haunglongbing", "Huanglongbing")
    condition = condition[0].upper() + condition[1:]
    return ClassInfo(class_id, crop_id, crop, condition, condition.lower() == "healthy")


class Classifier:
    def __init__(self, model_dir: Path):
        meta = json.loads((model_dir / "model.json").read_text())
        self.name = meta["name"]
        self.version = meta["version"]
        self.size = meta["image_size"]
        self.temperature = meta["temperature"]
        self.threshold = meta["threshold"]
        self.class_ids = meta["classes"]
        self.info = {i: describe(c) for i, c in enumerate(self.class_ids) if c != NOT_A_LEAF}
        self.not_a_leaf = self.class_ids.index(NOT_A_LEAF)
        self.cam_weights = np.load(model_dir / "cam_weights.npy")
        self.session = onnxruntime.InferenceSession(
            str(model_dir / "plant_disease.onnx"), providers=["CPUExecutionProvider"]
        )
        self.input_name = self.session.get_inputs()[0].name

    @property
    def crops(self) -> list[dict]:
        crops: dict[str, dict] = {}
        for info in self.info.values():
            entry = crops.setdefault(info.crop_id, {"id": info.crop_id, "name": info.crop, "classes": []})
            entry["classes"].append(info.class_id)
        return sorted(crops.values(), key=lambda c: c["name"])

    def predict(self, image: Image.Image, crop: str | None = None, top: int = 3) -> dict:
        started = time.perf_counter()
        pixels = np.asarray(to_model_square(image, self.size), np.float32)[None]
        logits, features = self.session.run(None, {self.input_name: pixels})

        scaled = logits[0] / self.temperature
        probs = np.exp(scaled - scaled.max())
        probs /= probs.sum()

        # Probabilities are never renormalised within the chosen crop: that would
        # turn a 5 % guess into "100 %" for crops with a single class.
        candidates = [i for i, info in self.info.items() if crop is None or info.crop_id == crop]
        ranked = sorted(candidates, key=lambda i: probs[i], reverse=True)[:top]
        best_overall = int(probs.argmax())

        if best_overall == self.not_a_leaf:
            status = "not_a_leaf"
            ranked = []
        elif probs[ranked[0]] < self.threshold:
            status = "uncertain"
        else:
            status = "ok"

        other_crop = None
        if crop and status != "not_a_leaf" and self.info[best_overall].crop_id != crop:
            other_crop = self.info[best_overall].crop_id

        return {
            "status": status,
            "predictions": [{**vars(self.info[i]), "confidence": round(float(probs[i]), 4)} for i in ranked],
            "suggested_crop": other_crop,
            "heatmap": self._heatmap(features[0], ranked[0]) if ranked else None,
            "model_version": self.version,
            "inference_ms": round((time.perf_counter() - started) * 1000),
        }

    def _heatmap(self, features: np.ndarray, class_index: int) -> str | None:
        """Class activation map as a transparent PNG, aligned with the centre square."""
        cam = np.maximum(features @ self.cam_weights[:, class_index], 0)
        if cam.max() <= 0:
            return None
        small = Image.fromarray((cam / cam.max() * 255).astype(np.uint8))
        alpha = np.asarray(small.resize((self.size, self.size), Image.Resampling.BICUBIC), np.float32)
        overlay = np.zeros((self.size, self.size, 4), np.uint8)
        overlay[..., :3] = HEAT_COLOUR
        overlay[..., 3] = (alpha * 0.65).astype(np.uint8)
        buffer = io.BytesIO()
        Image.fromarray(overlay).save(buffer, "PNG", optimize=True)
        return "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()
