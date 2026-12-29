"""Train one of the four models compared in the study.

cnn       small CNN from scratch, original images
baseline  MobileNetV2 transfer learning, original images
debiased  MobileNetV2 with background randomisation and class-balanced sampling
field     "debiased", then fine-tuned with some PlantDoc field photos (deployed)

Usage: python ml/train.py <name>
"""

import argparse
import json
import time

import numpy as np

from config import ARTIFACTS, BG_SIZE, CLASSES, IMG_SIZE, SEED

import keras
import tensorflow as tf
from keras import layers
from sklearn.metrics import f1_score

import data_io
from modeling import build, set_backbone_trainable

BATCH = 64


def geometric(fill: str, rotation: float, zoom: tuple, shift: float) -> keras.Sequential:
    return keras.Sequential(
        [
            layers.RandomFlip("horizontal_and_vertical"),
            layers.RandomRotation(rotation, fill_mode=fill),
            layers.RandomZoom(height_factor=zoom, fill_mode=fill),
            layers.RandomTranslation(shift, shift, fill_mode=fill),
        ]
    )


def make_augment(mode: str):
    """Return a function augmenting one batch of (image, mask, background)."""
    if mode == "plain":
        geo = geometric("reflect", 0.05, (-0.1, 0.1), 0.05)
        return lambda image, mask, bg, label: (geo(tf.cast(image, tf.float32), training=True), label)

    # Leaf may shrink to ~60 % of the frame, as it often does in field photos.
    geo_cutout = geometric("constant", 0.5, (-0.15, 0.7), 0.15)
    geo_full = geometric("reflect", 0.25, (-0.3, 0.1), 0.1)

    def augment(image, mask, bg, label):
        image = tf.cast(image, tf.float32)
        mask = tf.cast(mask, tf.float32)
        n = tf.shape(image)[0]

        def uniform(low, high):
            return tf.random.uniform((n, 1, 1, 1), low, high)

        stacked = geo_cutout(tf.concat([image, mask[..., None]], axis=-1), training=True)
        alpha = stacked[..., 3:] / 255.0
        bg = tf.image.random_crop(tf.cast(bg, tf.float32), tf.shape(image))
        composite = stacked[..., :3] * alpha + bg * (1.0 - alpha)

        # A mask that covers everything means "no segmentation" (field photos,
        # negatives): those images are never composited.
        has_mask = tf.reduce_min(mask, axis=[1, 2]) < 127.0
        use_composite = has_mask[:, None, None, None] & (uniform(0, 1) < 0.75)
        out = tf.where(use_composite, composite, geo_full(image, training=True))

        # Lighting, white balance, saturation, blur and sensor noise.
        out *= uniform(0.6, 1.4) * tf.random.uniform((n, 1, 1, 3), 0.85, 1.15)
        mean = tf.reduce_mean(out, axis=[1, 2], keepdims=True)
        out = (out - mean) * uniform(0.7, 1.3) + mean
        gray = tf.reduce_mean(out, axis=-1, keepdims=True)
        out = gray + (out - gray) * uniform(0.6, 1.4)
        blurred = tf.nn.avg_pool2d(out, 3, 1, "SAME")
        out = tf.where(uniform(0, 1) < 0.2, blurred, out)
        out += tf.random.normal(tf.shape(out)) * uniform(0.0, 8.0)
        return tf.clip_by_value(out, 0.0, 255.0), label

    return augment


class Sampler:
    """Draws training batches, either shuffled or class-balanced."""

    def __init__(self, name: str):
        self.name = name
        self.rng = np.random.default_rng(SEED)
        self.images, self.masks, self.labels = data_io.training_set()
        self.backgrounds = data_io.load("bg_train")
        self.by_class = [np.flatnonzero(self.labels == c) for c in range(len(CLASSES))]

        self.field_classes = []
        if name == "field":
            self.field_images, self.field_labels = data_io.plantdoc(data_io.TRAIN)
            self.field_by_class = {
                c: np.flatnonzero(self.field_labels == c) for c in np.unique(self.field_labels)
            }
            self.field_classes = list(self.field_by_class)

        if name in ("cnn", "baseline"):
            self.steps = len(self.labels) // BATCH
        else:
            self.steps = (400 if name == "debiased" else 250) * len(CLASSES) // BATCH

    def _balanced(self, size: int) -> np.ndarray:
        classes = self.rng.integers(len(CLASSES), size=size)
        return np.array([self.rng.choice(self.by_class[c]) for c in classes])

    def _backgrounds(self, size: int) -> np.ndarray:
        bg = self.backgrounds[self.rng.integers(len(self.backgrounds), size=size)]
        # Some plain colours, so "background" is not only photographic texture.
        for i in np.flatnonzero(self.rng.random(size) < 0.15):
            bg[i] = self.rng.integers(256, size=3)
        return bg

    def epoch(self):
        order = self.rng.permutation(len(self.labels))
        for step in range(self.steps):
            if self.name in ("cnn", "baseline"):
                index = order[step * BATCH : (step + 1) * BATCH]
                images, masks, labels = self.images[index], self.masks[index], self.labels[index]
            else:
                field = BATCH // 4 if self.field_classes else 0
                index = self._balanced(BATCH - field)
                images, masks, labels = self.images[index], self.masks[index], self.labels[index]
                if field:
                    classes = self.rng.choice(self.field_classes, size=field)
                    f = np.array([self.rng.choice(self.field_by_class[c]) for c in classes])
                    images = np.concatenate([images, self.field_images[f]])
                    masks = np.concatenate([masks, np.full((field, IMG_SIZE, IMG_SIZE), 255, np.uint8)])
                    labels = np.concatenate([labels, self.field_labels[f]])
            yield images, masks, self._backgrounds(BATCH), np.eye(len(CLASSES), dtype=np.float32)[labels]

    def dataset(self) -> tf.data.Dataset:
        square = (BATCH, IMG_SIZE, IMG_SIZE)
        signature = (
            tf.TensorSpec((*square, 3), tf.uint8),
            tf.TensorSpec(square, tf.uint8),
            tf.TensorSpec((BATCH, BG_SIZE, BG_SIZE, 3), tf.uint8),
            tf.TensorSpec((BATCH, len(CLASSES)), tf.float32),
        )
        mode = "plain" if self.name in ("cnn", "baseline") else "strong"
        return (
            tf.data.Dataset.from_generator(self.epoch, output_signature=signature)
            .map(make_augment(mode), num_parallel_calls=2)
            .prefetch(4)
        )


def validation_sets(name: str) -> dict:
    """Images used to pick the best epoch. Test data is never touched here."""
    images, masks, labels = data_io.plantvillage(data_io.VAL)
    neg_images, neg_labels = data_io.negatives("val")
    sets = {"original": (np.concatenate([images, neg_images]), np.concatenate([labels, neg_labels]))}
    if name in ("debiased", "field"):
        swapped = data_io.swap_background(images, masks, data_io.load("bg_train"), seed=SEED)
        sets["new_background"] = (swapped, labels)
    if name == "field":
        sets["field"] = data_io.plantdoc(data_io.VAL)
    return sets


def predict_logits(model: keras.Model, images: np.ndarray) -> np.ndarray:
    return np.concatenate(
        [model.predict_on_batch(images[i : i + 128].astype("float32")) for i in range(0, len(images), 128)]
    )


class SelectBest(keras.callbacks.Callback):
    """Keep the weights with the best mean macro-F1 over the validation sets."""

    def __init__(self, sets, path, history, stage):
        super().__init__()
        self.sets, self.path, self.history, self.stage = sets, path, history, stage

    def on_epoch_begin(self, epoch, logs=None):
        self.start = time.time()

    def on_epoch_end(self, epoch, logs=None):
        scores = {}
        for key, (images, labels) in self.sets.items():
            predicted = predict_logits(self.model, images).argmax(1)
            scores[key] = f1_score(labels, predicted, labels=np.unique(labels), average="macro")
        score = float(np.mean(list(scores.values())))
        best = max((h["score"] for h in self.history), default=-1.0)
        self.history.append(
            {
                "stage": self.stage,
                "epoch": epoch + 1,
                "loss": float(logs["loss"]),
                "score": score,
                **{f"val_f1_{k}": float(v) for k, v in scores.items()},
                "seconds": round(time.time() - self.start),
            }
        )
        print(json.dumps(self.history[-1]), flush=True)
        if score > best:
            self.model.save_weights(self.path)


def fit(model, sampler, sets, path, history, stage, epochs, lr):
    if epochs == 0:
        return
    schedule = keras.optimizers.schedules.CosineDecay(lr, epochs * sampler.steps, alpha=0.05)
    model.compile(
        optimizer=keras.optimizers.Adam(schedule),
        loss=keras.losses.CategoricalCrossentropy(from_logits=True, label_smoothing=0.05),
        jit_compile=False,
    )
    model.fit(
        sampler.dataset().repeat(),
        epochs=epochs,
        steps_per_epoch=sampler.steps,
        callbacks=[SelectBest(sets, path, history, stage)],
        verbose=0,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", choices=["cnn", "baseline", "debiased", "field"])
    args = parser.parse_args()
    keras.utils.set_random_seed(SEED)
    ARTIFACTS.mkdir(parents=True, exist_ok=True)
    path = ARTIFACTS / f"{args.name}.weights.h5"

    sampler = Sampler(args.name)
    sets = validation_sets(args.name)
    history = []
    start = time.time()

    if args.name == "cnn":
        fit(build("cnn"), sampler, sets, path, history, "scratch", 10, 1e-3)
    elif args.name == "field":
        model = build("mobilenet", pretrained=False)
        model.load_weights(ARTIFACTS / "debiased.weights.h5")
        set_backbone_trainable(model, True)
        fit(model, sampler, sets, path, history, "finetune", 6, 5e-5)
    else:
        model = build("mobilenet")
        head_epochs, tune_epochs = (1, 3) if args.name == "baseline" else (3, 10)
        set_backbone_trainable(model, False)
        fit(model, sampler, sets, path, history, "head", head_epochs, 1e-3)
        set_backbone_trainable(model, True)
        fit(model, sampler, sets, path, history, "finetune", tune_epochs, 2e-4)

    (ARTIFACTS / f"{args.name}.history.json").write_text(
        json.dumps({"minutes": round((time.time() - start) / 60, 1), "epochs": history}, indent=2)
    )
    print(f"done: {path} in {(time.time() - start) / 60:.1f} min")


if __name__ == "__main__":
    main()
