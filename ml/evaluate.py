"""Measure all trained models and write the results used in the README.

Test sets
  lab             PlantVillage test leaves, original background
  new_background  the same leaves pasted onto backgrounds never seen in training
  field           PlantDoc test photos (never used to train or select any model)
  field_all       every PlantDoc photo, only for models that saw none of them
  not_leaf        everyday photos that should be rejected

Also fits the confidence calibration of the deployed model on validation data
and runs the background-only probe that shows how biased the dataset is.

Usage: python ml/evaluate.py
"""

import csv
import json

import numpy as np

from config import ARTIFACTS, CLASSES, IMG_SIZE, PLANT_CLASSES, RESULTS, SEED

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import minimize_scalar
from scipy.special import log_softmax, softmax
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix, f1_score, precision_recall_fscore_support

import data_io
from modeling import build
from train import predict_logits

MODELS = {
    "cnn": "CNN from scratch",
    "baseline": "MobileNetV2 baseline",
    "debiased": "MobileNetV2 debiased",
    "field": "Debiased + field photos",
}
DEPLOYED = "field"
TEXT, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600"]


def metrics(logits, labels, temperature=1.0) -> dict:
    probs = softmax(logits / temperature, axis=1)
    predicted, confidence = probs.argmax(1), probs.max(1)
    correct = predicted == labels

    rng = np.random.default_rng(SEED)
    boot = [correct[rng.integers(len(correct), size=len(correct))].mean() for _ in range(2000)]

    bins = np.minimum((confidence * 15).astype(int), 14)
    ece = sum(
        abs(correct[bins == b].mean() - confidence[bins == b].mean()) * (bins == b).mean()
        for b in np.unique(bins)
    )
    return {
        "n": int(len(labels)),
        "accuracy": float(correct.mean()),
        "accuracy_ci95": [float(np.percentile(boot, 2.5)), float(np.percentile(boot, 97.5))],
        "macro_f1": float(f1_score(labels, predicted, labels=np.unique(labels), average="macro")),
        "ece": float(ece),
    }


def crop_known_accuracy(logits, labels) -> float:
    """Accuracy when the user tells the app which crop the leaf is from."""
    crops = [c.split("___")[0] for c in PLANT_CLASSES]
    hits = 0
    for row, label in zip(logits, labels, strict=True):
        allowed = [i for i, crop in enumerate(crops) if crop == crops[label]]
        hits += allowed[int(np.argmax(row[allowed]))] == label
    return float(hits / len(labels))


def background_probe() -> dict:
    """Can the class be guessed from 8 border pixels, with no leaf in sight?"""
    s = IMG_SIZE - 3
    points = [(2, 2), (2, s // 2), (2, s), (s // 2, 2), (s // 2, s), (s, 2), (s, s // 2), (s, s)]

    def border(images):
        return np.stack([images[:, y, x] for y, x in points], axis=1).reshape(len(images), -1)

    train_images, _, train_labels = data_io.plantvillage(data_io.TRAIN)
    test_images, test_masks, test_labels = data_io.plantvillage(data_io.TEST)
    forest = RandomForestClassifier(n_estimators=100, random_state=SEED, n_jobs=-1, min_samples_leaf=2)
    forest.fit(border(train_images), train_labels)
    swapped = data_io.swap_background(test_images, test_masks, data_io.load("bg_unseen"), SEED)
    majority = np.bincount(train_labels).argmax()
    return {
        "border_pixels_only_accuracy": float(forest.score(border(test_images), test_labels)),
        "same_probe_after_background_swap": float(forest.score(border(swapped), test_labels)),
        "always_guess_largest_class": float((test_labels == majority).mean()),
        "random_guess": 1 / len(PLANT_CLASSES),
    }


def calibration(model) -> tuple[float, float]:
    """Fit temperature and the "not sure" threshold on validation data only."""
    images, masks, labels = data_io.plantvillage(data_io.VAL)
    swapped = data_io.swap_background(images, masks, data_io.load("bg_train"), seed=SEED)
    field_images, field_labels = data_io.plantdoc(data_io.VAL)
    sets = [
        (predict_logits(model, x), y)
        for x, y in ((images, labels), (swapped, labels), (field_images, field_labels))
    ]

    def nll(log_t):
        # Each set counts equally, so the small field set is not drowned out.
        return sum(-log_softmax(z / np.exp(log_t), axis=1)[np.arange(len(y)), y].mean() for z, y in sets)

    temperature = float(np.exp(minimize_scalar(nll, bounds=(-2, 3), method="bounded").x))

    logits, truth = sets[-1]
    probs = softmax(logits / temperature, axis=1)
    confidence, correct = probs.max(1), probs.argmax(1) == truth
    threshold = 0.9
    for candidate in np.arange(0.40, 0.90, 0.01):
        accepted = confidence >= candidate
        if accepted.sum() >= 20 and correct[accepted].mean() >= 0.75:
            threshold = float(candidate)
            break
    return temperature, round(float(threshold), 2)


def selective(logits, labels, temperature, threshold) -> dict:
    probs = softmax(logits / temperature, axis=1)
    accepted = probs.max(1) >= threshold
    correct = probs.argmax(1) == labels
    return {
        "answered": float(accepted.mean()),
        "accuracy_when_answered": float(correct[accepted].mean()) if accepted.any() else None,
    }


def style(ax):
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(colors=MUTED, length=0, labelsize=9)
    ax.set_axisbelow(True)


def plot_comparison(results):
    groups = [("lab", "Lab photos"), ("new_background", "New backgrounds"), ("field", "Field photos")]
    fig, ax = plt.subplots(figsize=(9, 4.2), dpi=180)
    width = 0.19
    for i, (key, name) in enumerate(MODELS.items()):
        x = np.arange(len(groups)) + (i - 1.5) * (width + 0.015)
        values = [100 * results[key][g]["accuracy"] for g, _ in groups]
        ax.bar(x, values, width, color=SERIES[i], label=name)
        for xi, value in zip(x, values, strict=True):
            ax.text(xi, value + 1.5, f"{value:.0f}", ha="center", color=TEXT, fontsize=8)
    ax.set_xticks(range(len(groups)), [g for _, g in groups], color=TEXT)
    ax.set_ylim(0, 108)
    ax.set_yticks(range(0, 101, 25))
    ax.yaxis.grid(True, color=GRID, linewidth=0.8)
    style(ax)
    ax.set_title("Test accuracy (%)", loc="left", color=TEXT, fontsize=11, pad=34)
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1.0), ncol=4, frameon=False, fontsize=8.5)
    fig.tight_layout()
    fig.savefig(RESULTS / "model_comparison.png")
    plt.close(fig)


def plot_history():
    fig, ax = plt.subplots(figsize=(9, 4), dpi=180)
    for i, (key, name) in enumerate(MODELS.items()):
        history = json.loads((ARTIFACTS / f"{key}.history.json").read_text())["epochs"]
        ax.plot(
            range(1, len(history) + 1),
            [100 * h["score"] for h in history],
            color=SERIES[i],
            linewidth=2,
            label=name,
        )
    ax.yaxis.grid(True, color=GRID, linewidth=0.8)
    style(ax)
    ax.set_xlabel("epoch", color=MUTED, fontsize=9)
    ax.set_title("Validation macro-F1 (%)", loc="left", color=TEXT, fontsize=11, pad=34)
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1.0), ncol=4, frameon=False, fontsize=8.5)
    fig.text(
        0.01,
        0.01,
        "Each model is validated on its own validation mix; compare curve shapes, not heights.",
        color=MUTED,
        fontsize=8,
    )
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(RESULTS / "training_curves.png")
    plt.close(fig)


def pretty(name: str) -> str:
    return name.replace("___", ": ").replace("_", " ")


def plot_confusion(logits, labels):
    matrix = confusion_matrix(labels, logits.argmax(1), labels=range(len(CLASSES))).astype(float)
    matrix = matrix[: len(PLANT_CLASSES)]
    matrix /= matrix.sum(1, keepdims=True)
    cmap = matplotlib.colors.LinearSegmentedColormap.from_list("blue", ["#ffffff", "#257de0", "#0b2e57"])
    fig, ax = plt.subplots(figsize=(13, 11.5), dpi=150)
    image = ax.imshow(matrix, cmap=cmap, vmin=0, vmax=1, aspect="auto")
    ax.set_xticks(range(len(CLASSES)), [pretty(c) for c in CLASSES], rotation=90, fontsize=7, color=TEXT)
    ax.set_yticks(range(len(PLANT_CLASSES)), [pretty(c) for c in PLANT_CLASSES], fontsize=7, color=TEXT)
    ax.set_xlabel("predicted", color=MUTED)
    ax.set_ylabel("true", color=MUTED)
    ax.tick_params(length=0)
    ax.set_title("Deployed model, lab test set (share of each true class)", loc="left", color=TEXT)
    fig.colorbar(image, ax=ax, fraction=0.025, pad=0.01)
    fig.tight_layout()
    fig.savefig(RESULTS / "confusion_matrix.png")
    plt.close(fig)


def main():
    RESULTS.mkdir(exist_ok=True)
    images, masks, labels = data_io.plantvillage(data_io.TEST)
    swapped = data_io.swap_background(images, masks, data_io.load("bg_unseen"), SEED)
    field_images, field_labels = data_io.plantdoc(data_io.TEST)
    all_images, all_labels = data_io.plantdoc(None)
    neg_images, neg_labels = data_io.negatives("test")

    results, deployed_logits = {}, {}
    for key in MODELS:
        print(f"evaluating {key} ...", flush=True)
        model = build("cnn" if key == "cnn" else "mobilenet", pretrained=False)
        model.load_weights(ARTIFACTS / f"{key}.weights.h5")
        logits = {
            "lab": predict_logits(model, images),
            "new_background": predict_logits(model, swapped),
            "field": predict_logits(model, field_images),
            "not_leaf": predict_logits(model, neg_images),
        }
        entry = {
            "lab": metrics(logits["lab"], labels),
            "new_background": metrics(logits["new_background"], labels),
            "field": metrics(logits["field"], field_labels),
            "not_leaf": {
                "n": len(neg_labels),
                "rejected": float((logits["not_leaf"].argmax(1) == neg_labels).mean()),
            },
        }
        entry["field"]["crop_known_accuracy"] = crop_known_accuracy(logits["field"], field_labels)
        if key != "field":
            every = predict_logits(model, all_images)
            entry["field_all"] = metrics(every, all_labels)
            entry["field_all"]["crop_known_accuracy"] = crop_known_accuracy(every, all_labels)
        results[key] = entry
        if key == DEPLOYED:
            deployed_logits = logits
            temperature, threshold = calibration(model)

    deployed = {
        "model": DEPLOYED,
        "temperature": temperature,
        "threshold": threshold,
        "lab": metrics(deployed_logits["lab"], labels, temperature),
        "field": metrics(deployed_logits["field"], field_labels, temperature),
        "lab_with_threshold": selective(deployed_logits["lab"], labels, temperature, threshold),
        "field_with_threshold": selective(deployed_logits["field"], field_labels, temperature, threshold),
    }

    print("running background probe ...", flush=True)
    summary = {
        "models": {k: {"name": MODELS[k], **v} for k, v in results.items()},
        "deployed": deployed,
        "background_probe": background_probe(),
        "data": json.loads((RESULTS / "data_stats.json").read_text()),
    }
    (RESULTS / "metrics.json").write_text(json.dumps(summary, indent=2))

    precision, recall, f1, support = precision_recall_fscore_support(
        labels, deployed_logits["lab"].argmax(1), labels=range(len(PLANT_CLASSES)), zero_division=0
    )
    with open(RESULTS / "per_class_lab_test.csv", "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["class", "precision", "recall", "f1", "test_images"])
        for i, name in enumerate(PLANT_CLASSES):
            writer.writerow([name, f"{precision[i]:.4f}", f"{recall[i]:.4f}", f"{f1[i]:.4f}", support[i]])

    plot_comparison(results)
    plot_history()
    plot_confusion(deployed_logits["lab"], labels)
    print(json.dumps({k: summary[k] for k in ("models", "deployed", "background_probe")}, indent=2))


if __name__ == "__main__":
    main()
