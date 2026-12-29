"""Turn the raw datasets into cached arrays with leak-free splits.

* PlantVillage is split by physical leaf (and by identical pixels), so photos of
  one leaf can never sit in both training and test data.
* Leaf masks are derived from the segmented images; they allow backgrounds to
  be replaced during training and testing.
* Backgrounds, "not a leaf" examples and test images are all disjoint.

Usage: python ml/prepare_data.py
"""

import hashlib
import json
import os
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from functools import partial

import numpy as np
from PIL import Image
from scipy import ndimage

from config import (
    BG_SIZE,
    CACHE,
    CLASSES,
    DATA,
    IMG_SIZE,
    PLANT_CLASSES,
    PLANTDOC_MAP,
    RESULTS,
    SEED,
)
from app.preprocess import to_model_square

TRAIN, VAL, TEST = 0, 1, 2
PV = DATA / "pv"
WORKERS = max(2, (os.cpu_count() or 2) - 2)


def read_square(path, size: int) -> np.ndarray:
    with Image.open(path) as image:
        return np.asarray(to_model_square(image, size), np.uint8)


def read_many(paths, size: int) -> np.ndarray:
    with ProcessPoolExecutor(WORKERS) as pool:
        return np.stack(list(pool.map(partial(read_square, size=size), paths, chunksize=64)))


def leaf_mask(path) -> np.ndarray:
    """The segmented images are black outside the leaf."""
    if path is None:  # no segmentation: a full mask is never composited
        return np.full((IMG_SIZE, IMG_SIZE), 255, np.uint8)
    with Image.open(path) as image:
        pixels = np.asarray(image.convert("RGB"))
    mask = pixels.max(axis=2) > 20
    mask = ndimage.binary_opening(mask, iterations=1)
    mask = ndimage.binary_fill_holes(mask)
    resized = to_model_square(Image.fromarray(mask.astype(np.uint8) * 255).convert("RGB"), IMG_SIZE)
    return np.asarray(resized)[..., 0]


def leaf_key(file_name: str) -> str:
    """Same normalisation the PlantVillage maintainers use for leaf-map.json."""
    key = file_name.split("___")[-1].split("copy")[0]
    for suffix in (".jpg", ".JPG", ".png", ".PNG"):
        key = key.replace(suffix, "")
    return key.strip().lower()


def plantvillage(stats: dict):
    leaf_map = json.loads((PV / "leaf-map.json").read_text(encoding="utf-8"))
    paths, mask_paths, labels, groups = [], [], [], []
    mapped = 0
    for label, name in enumerate(PLANT_CLASSES):
        segmented = {}
        for p in (PV / "raw/segmented" / name).iterdir():
            stem = p.stem.replace("_final_masked", "")
            segmented[stem] = p
            # Some colour files lack the id prefix their segmented copy has.
            segmented.setdefault(stem.split("___")[-1], p)
        for path in sorted((PV / "raw/color" / name).iterdir()):
            matches = [m for m in leaf_map.get(leaf_key(path.name), []) if m.startswith(name + ":::")]
            mapped += bool(matches)
            paths.append(path)
            mask_paths.append(segmented.get(path.stem) or segmented.get(path.stem.split("___")[-1]))
            labels.append(label)
            groups.append(matches[0] if matches else f"{name}:::{path.name}")

    print(f"reading {len(paths)} PlantVillage images ...", flush=True)
    images = read_many(paths, IMG_SIZE)
    print("building leaf masks ...", flush=True)
    with ProcessPoolExecutor(WORKERS) as pool:
        masks = np.stack(list(pool.map(leaf_mask, mask_paths, chunksize=64)))
    labels = np.array(labels, np.int64)

    # Merge groups that share identical pixels.
    parent = {g: g for g in groups}

    def find(g):
        while parent[g] != g:
            parent[g] = parent[parent[g]]
            g = parent[g]
        return g

    first_seen, duplicates = {}, 0
    for image, group in zip(images, groups, strict=True):
        digest = hashlib.md5(image.tobytes()).digest()
        if digest in first_seen:
            duplicates += 1
            parent[find(group)] = find(first_seen[digest])
        else:
            first_seen[digest] = group

    members = defaultdict(list)
    for index, group in enumerate(groups):
        members[find(group)].append(index)

    # 70 / 15 / 15 per class, assigning whole leaves.
    rng = np.random.default_rng(SEED)
    split = np.full(len(labels), TRAIN, np.int8)
    for label in range(len(PLANT_CLASSES)):
        ids = sorted(g for g, m in members.items() if labels[m[0]] == label)
        rng.shuffle(ids)
        total = int((labels == label).sum())
        taken = {TEST: 0, VAL: 0}
        for group in ids:
            for part in (TEST, VAL):
                if taken[part] < round(0.15 * total):
                    split[members[group]] = part
                    taken[part] += len(members[group])
                    break

    for index_group in members.values():
        assert len(set(split[index_group])) == 1, "a leaf leaked across splits"

    stats["plantvillage"] = {
        "images": len(labels),
        "leaf_groups": len(members),
        "images_with_leaf_id": mapped,
        "exact_duplicates": duplicates,
        "without_mask": int(sum(p is None for p in mask_paths)),
        "train": int((split == TRAIN).sum()),
        "val": int((split == VAL).sum()),
        "test": int((split == TEST).sum()),
        "per_class": {n: int((labels == i).sum()) for i, n in enumerate(PLANT_CLASSES)},
    }
    np.save(CACHE / "pv_images.npy", images)
    np.save(CACHE / "pv_masks.npy", masks)
    np.save(CACHE / "pv_labels.npy", labels)
    np.save(CACHE / "pv_split.npy", split)


def flat_colours(count: int, rng) -> np.ndarray:
    """Plain colours and gradients: inputs that are obviously not leaves."""
    out = np.empty((count, IMG_SIZE, IMG_SIZE, 3), np.uint8)
    ramp = np.linspace(0, 1, IMG_SIZE)[None, :, None]
    for i in range(count):
        a, b = rng.integers(256, size=(2, 3))
        mix = ramp * (i % 2)
        gradient = a * (1 - mix) + b * mix + rng.normal(0, rng.uniform(0, 12), (IMG_SIZE, IMG_SIZE, 3))
        out[i] = np.clip(gradient, 0, 255)
    return out


def imagenette(stats: dict):
    root = DATA / "imagenette" / "imagenette2-160"
    rng = np.random.default_rng(SEED)
    train = sorted(root.glob("train/*/*.JPEG"))
    held_out = sorted(root.glob("val/*/*.JPEG"))
    rng.shuffle(train)
    rng.shuffle(held_out)

    parts = {
        "bg_train": (train[:3000], BG_SIZE),
        "neg_train": (train[3000:4400], IMG_SIZE),
        "neg_val": (train[4400:4650], IMG_SIZE),
        "neg_test": (held_out[:500], IMG_SIZE),
        "bg_unseen": (held_out[500:1500], BG_SIZE),
    }
    for name, (paths, size) in parts.items():
        print(f"reading {name} ({len(paths)}) ...", flush=True)
        images = read_many(paths, size)
        if name in ("neg_train", "neg_val"):
            images = np.concatenate([images, flat_colours(len(images) // 8, rng)])
        np.save(CACHE / f"{name}.npy", images)
        stats[name] = len(images)


def plantdoc(stats: dict):
    rng = np.random.default_rng(SEED)
    images, labels, splits, seen = [], [], [], set()
    skipped = 0
    # Test first, so a duplicate is dropped from the training side.
    for folder_split in ("test", "train"):
        for folder in sorted((DATA / "plantdoc" / folder_split).iterdir()):
            label = CLASSES.index(PLANTDOC_MAP[folder.name.lower()])
            files = sorted(folder.iterdir())
            rng.shuffle(files)
            for position, path in enumerate(files):
                try:
                    image = read_square(path, IMG_SIZE)
                except (OSError, ValueError, Image.DecompressionBombError):
                    skipped += 1
                    continue
                digest = hashlib.md5(image.tobytes()).digest()
                if digest in seen:
                    skipped += 1
                    continue
                seen.add(digest)
                if folder_split == "test":
                    split = TEST
                else:
                    split = VAL if position < 0.15 * len(files) else TRAIN
                images.append(image)
                labels.append(label)
                splits.append(split)

    splits = np.array(splits, np.int8)
    np.save(CACHE / "pdoc_images.npy", np.stack(images))
    np.save(CACHE / "pdoc_labels.npy", np.array(labels, np.int64))
    np.save(CACHE / "pdoc_split.npy", splits)
    stats["plantdoc"] = {
        "train": int((splits == TRAIN).sum()),
        "val": int((splits == VAL).sum()),
        "test": int((splits == TEST).sum()),
        "classes": len(set(labels)),
        "unreadable_or_duplicate": skipped,
    }


def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    RESULTS.mkdir(exist_ok=True)
    stats = {"seed": SEED, "image_size": IMG_SIZE}
    plantvillage(stats)
    imagenette(stats)
    plantdoc(stats)
    (RESULTS / "data_stats.json").write_text(json.dumps(stats, indent=2))
    print(json.dumps({k: v for k, v in stats.items() if k != "plantvillage"}, indent=2))
    print({k: v for k, v in stats["plantvillage"].items() if k != "per_class"})


if __name__ == "__main__":
    main()
