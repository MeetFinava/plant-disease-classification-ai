"""Export the deployed model to ONNX, with everything the API needs to use it.

Writes models/plant_disease.onnx, models/model.json and models/cam_weights.npy.

Usage: python ml/export_onnx.py
"""

import json
from datetime import date

import numpy as np

import config
from config import ARTIFACTS, CLASSES, IMG_SIZE, MODELS, RESULTS

import keras
import onnxruntime
from PIL import Image

import data_io
from modeling import build


def main():
    summary = json.loads((RESULTS / "metrics.json").read_text())
    deployed = summary["deployed"]
    model = build("mobilenet", pretrained=False)
    model.load_weights(ARTIFACTS / f"{deployed['model']}.weights.h5")
    two_headed = keras.Model(model.inputs, [model.output, model.get_layer("features").output])

    sample = np.random.default_rng(0).uniform(0, 255, (4, IMG_SIZE, IMG_SIZE, 3)).astype("float32")
    expected = two_headed.predict(sample, verbose=0)

    MODELS.mkdir(exist_ok=True)
    path = MODELS / "plant_disease.onnx"
    two_headed.export(path, format="onnx", verbose=False)

    session = onnxruntime.InferenceSession(str(path), providers=["CPUExecutionProvider"])
    actual = session.run(None, {session.get_inputs()[0].name: sample})
    for got, want in zip(actual, expected, strict=True):
        np.testing.assert_allclose(got, want, atol=1e-3)

    # The dense layer's weights turn feature maps into class activation maps.
    np.save(MODELS / "cam_weights.npy", model.get_layer("logits").get_weights()[0])

    (MODELS / "model.json").write_text(
        json.dumps(
            {
                "name": "MobileNetV2 (debiased, fine-tuned with field photos)",
                "version": date.today().isoformat(),
                "image_size": IMG_SIZE,
                "classes": CLASSES,
                "temperature": deployed["temperature"],
                "threshold": deployed["threshold"],
            },
            indent=2,
        )
    )
    print(f"exported {path} ({path.stat().st_size / 1e6:.1f} MB), verified against Keras")
    export_samples()


def export_samples():
    """Save four demo leaves for the web app, drawn at random from the test set."""
    images, _, labels = data_io.plantvillage(data_io.TEST)
    folder = config.ROOT / "frontend" / "public" / "samples"
    folder.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(config.SEED)
    for name in ("Apple___Apple_scab", "Grape___Black_rot", "Potato___Early_blight", "Tomato___healthy"):
        index = rng.choice(np.flatnonzero(labels == CLASSES.index(name)))
        Image.fromarray(images[index]).save(folder / f"{name}.jpg", quality=92)


if __name__ == "__main__":
    main()
