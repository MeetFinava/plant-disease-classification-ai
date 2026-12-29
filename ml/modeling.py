"""Model definitions."""

from config import CLASSES, IMG_SIZE

import keras
from keras import layers


def build(kind: str, pretrained: bool = True) -> keras.Model:
    """Return a model mapping 0-255 RGB images to class logits.

    ``kind`` is "cnn" (small network trained from scratch) or "mobilenet"
    (MobileNetV2 transfer learning). Both end in global average pooling and a
    single dense layer, which is what makes class activation maps exact.
    """
    inputs = keras.Input((IMG_SIZE, IMG_SIZE, 3), name="image")
    x = layers.Rescaling(1 / 127.5, offset=-1)(inputs)

    if kind == "cnn":
        for filters in (32, 64, 128, 256, 256):
            x = layers.Conv2D(filters, 3, padding="same", use_bias=False)(x)
            x = layers.BatchNormalization()(x)
            x = layers.ReLU()(x)
            x = layers.MaxPooling2D()(x)
    elif kind == "mobilenet":
        backbone = keras.applications.MobileNetV2(
            input_tensor=x,
            include_top=False,
            weights="imagenet" if pretrained else None,
        )
        x = backbone.output
    else:
        raise ValueError(f"unknown model kind: {kind}")

    x = layers.Activation("linear", name="features")(x)
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.Dropout(0.3)(x)
    outputs = layers.Dense(len(CLASSES), name="logits")(x)
    return keras.Model(inputs, outputs)


def set_backbone_trainable(model: keras.Model, trainable: bool) -> None:
    """Freeze or unfreeze everything below the classification head.

    Batch-norm layers of the pretrained backbone always stay frozen: updating
    their statistics on a new domain hurts accuracy and slows training.
    """
    for layer in model.layers:
        if layer.name == "logits":
            layer.trainable = True
        elif isinstance(layer, layers.BatchNormalization):
            layer.trainable = False
        else:
            layer.trainable = trainable
