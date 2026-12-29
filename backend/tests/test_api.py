"""API tests against the real exported model."""

import io
from pathlib import Path

import numpy as np
import pytest
from app.classifier import describe
from app.main import app
from fastapi.testclient import TestClient
from PIL import Image

SAMPLES = Path(__file__).resolve().parents[2] / "frontend" / "public" / "samples"


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as test_client:
        if test_client.app.state.classifier is None:
            pytest.skip("no trained model in models/")
        yield test_client


def png(array: np.ndarray) -> bytes:
    buffer = io.BytesIO()
    Image.fromarray(array).save(buffer, "PNG")
    return buffer.getvalue()


def upload(client, data: bytes, **form):
    return client.post("/api/predict", files={"file": ("leaf.png", data, "image/png")}, data=form)


def test_health(client):
    assert client.get("/api/health").json()["status"] == "ok"


def test_model_lists_fourteen_crops_and_38_classes(client):
    crops = client.get("/api/model").json()["crops"]
    assert len(crops) == 14
    assert sum(len(c["classes"]) for c in crops) == 38


@pytest.mark.parametrize("sample", sorted(SAMPLES.glob("*.jpg")), ids=lambda p: p.stem)
def test_sample_leaves_are_classified_correctly(client, sample):
    body = upload(client, sample.read_bytes()).json()
    # Sample files are named after their true class.
    assert body["predictions"][0]["class_id"] == sample.stem.replace("~", " ")
    assert body["heatmap"].startswith("data:image/png;base64,")


def test_result_is_deterministic(client):
    sample = sorted(SAMPLES.glob("*.jpg"))[0].read_bytes()
    assert upload(client, sample).json()["predictions"] == upload(client, sample).json()["predictions"]


def test_flat_colour_is_not_a_leaf(client):
    body = upload(client, png(np.full((200, 200, 3), (40, 90, 200), np.uint8))).json()
    assert body["status"] == "not_a_leaf"
    assert body["predictions"] == []


def test_crop_filter_restricts_the_classes(client):
    sample = sorted(SAMPLES.glob("*.jpg"))[0].read_bytes()
    body = upload(client, sample, crop="tomato").json()
    assert {p["crop_id"] for p in body["predictions"]} <= {"tomato"}
    assert sum(p["confidence"] for p in body["predictions"]) <= 1.001


def test_unknown_crop_is_rejected(client):
    assert upload(client, b"x", crop="banana").status_code == 422


def test_non_image_is_rejected(client):
    assert upload(client, b"definitely not an image").status_code == 400


def test_tiny_image_is_rejected(client):
    assert upload(client, png(np.zeros((10, 10, 3), np.uint8))).status_code == 400


def test_oversized_upload_is_rejected(client, monkeypatch):
    monkeypatch.setattr("app.main.MAX_UPLOAD_BYTES", 10)
    assert upload(client, png(np.zeros((100, 100, 3), np.uint8))).status_code == 413


def test_class_names_are_readable():
    info = describe("Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot")
    assert (info.crop_id, info.crop, info.condition) == ("corn", "Corn", "Cercospora leaf spot")
    assert describe("Pepper,_bell___healthy").healthy
