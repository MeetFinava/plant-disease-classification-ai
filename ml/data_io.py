"""Loading the cached arrays written by prepare_data.py."""

import numpy as np

from config import CACHE, CLASSES, IMG_SIZE, NOT_A_LEAF

TRAIN, VAL, TEST = 0, 1, 2
NEG_LABEL = CLASSES.index(NOT_A_LEAF)


def load(name: str) -> np.ndarray:
    # Memory-mapped: selecting one split then copies only that split into RAM.
    return np.load(CACHE / f"{name}.npy", mmap_mode="r")


def plantvillage(split: int):
    """Return images, leaf masks and labels of one PlantVillage split."""
    keep = load("pv_split") == split
    return load("pv_images")[keep], load("pv_masks")[keep], load("pv_labels")[keep]


def training_set():
    """PlantVillage training leaves followed by the "not a leaf" examples.

    Filled in chunks: concatenating whole arrays would briefly need twice the
    memory, too much for a free Colab machine.
    """
    index = np.flatnonzero(load("pv_split") == TRAIN)
    pv_images, pv_masks = load("pv_images"), load("pv_masks")
    neg_images, neg_labels = negatives("train")
    count = len(index) + len(neg_images)

    images = np.empty((count, *pv_images.shape[1:]), np.uint8)
    masks = np.full((count, *pv_masks.shape[1:]), 255, np.uint8)
    for start in range(0, len(index), 2000):
        rows = index[start : start + 2000]
        images[start : start + len(rows)] = pv_images[rows]
        masks[start : start + len(rows)] = pv_masks[rows]
    images[len(index) :] = neg_images
    return images, masks, np.concatenate([load("pv_labels")[index], neg_labels])


def plantdoc(split: int | None = None):
    images, labels = load("pdoc_images"), load("pdoc_labels")
    if split is None:
        return images, labels
    keep = load("pdoc_split") == split
    return images[keep], labels[keep]


def negatives(split: str):
    images = load(f"neg_{split}")
    return images, np.full(len(images), NEG_LABEL, dtype=np.int64)


def swap_background(images, masks, backgrounds, seed: int) -> np.ndarray:
    """Paste each segmented leaf, unchanged, onto a randomly chosen background."""
    rng = np.random.default_rng(seed)
    out = np.empty_like(images)
    offset = (backgrounds.shape[1] - IMG_SIZE) // 2
    for i, bg_index in enumerate(rng.integers(len(backgrounds), size=len(images))):
        bg = backgrounds[bg_index, offset : offset + IMG_SIZE, offset : offset + IMG_SIZE]
        out[i] = np.where(masks[i][..., None] > 127, images[i], bg)
    return out
