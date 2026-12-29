"""Plant disease detection API.

Also serves the built web app when FRONTEND_DIST exists, so one container is
enough to run the whole project.
"""

import json
import logging
import os
import warnings
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import APIRouter, FastAPI, File, Form, HTTPException, Request, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from PIL import Image, UnidentifiedImageError

from .classifier import Classifier

ROOT = Path(__file__).resolve().parents[2]
MODEL_DIR = Path(os.getenv("MODEL_DIR", ROOT / "models"))
METRICS_FILE = Path(os.getenv("METRICS_FILE", ROOT / "results" / "metrics.json"))
FRONTEND_DIST = Path(os.getenv("FRONTEND_DIST", ROOT / "frontend" / "dist"))
MAX_UPLOAD_BYTES = int(float(os.getenv("MAX_UPLOAD_MB", "10")) * 1024 * 1024)
MIN_SIDE = 64
CORS_ORIGINS = [
    o.strip()
    for o in os.getenv("CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(",")
    if o.strip()
]

# A small file can decode to an enormous bitmap; refuse those.
Image.MAX_IMAGE_PIXELS = 40_000_000
warnings.simplefilter("error", Image.DecompressionBombWarning)

log = logging.getLogger("plant-api")


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        app.state.classifier = Classifier(MODEL_DIR)
    except (OSError, ValueError, KeyError) as error:
        log.error("could not load the model from %s: %s", MODEL_DIR, error)
        app.state.classifier = None
    yield


app = FastAPI(title="Plant Disease Detection API", version="2.0.0", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.middleware("http")
async def security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    return response


api = APIRouter(prefix="/api")


def classifier(request: Request) -> Classifier:
    model = request.app.state.classifier
    if model is None:
        raise HTTPException(503, "The model is not loaded.")
    return model


@api.get("/health")
def health(request: Request):
    model = classifier(request)
    return {"status": "ok", "model_version": model.version}


@api.get("/model")
def model_info(request: Request):
    model = classifier(request)
    return {
        "name": model.name,
        "version": model.version,
        "threshold": model.threshold,
        "crops": model.crops,
        "max_upload_mb": round(MAX_UPLOAD_BYTES / 1024 / 1024),
    }


@api.get("/metrics")
def metrics():
    """Evaluation results shown on the research page."""
    if not METRICS_FILE.exists():
        raise HTTPException(404, "No evaluation results found.")
    return json.loads(METRICS_FILE.read_text())


# A plain function: FastAPI runs it in a worker thread, so inference does not
# block other requests.
@api.post("/predict")
def predict(request: Request, file: UploadFile = File(...), crop: str | None = Form(None)):
    model = classifier(request)
    if crop and crop not in {c["id"] for c in model.crops}:
        raise HTTPException(422, f"Unknown crop '{crop}'.")
    if file.size is not None and file.size > MAX_UPLOAD_BYTES:
        raise HTTPException(413, "The image is too large.")

    try:
        image = Image.open(file.file, formats=("JPEG", "PNG", "WEBP"))
        if min(image.size) < MIN_SIDE:
            raise HTTPException(400, f"The image must be at least {MIN_SIDE} pixels on each side.")
        image.load()
    except (UnidentifiedImageError, OSError, SyntaxError, ValueError):
        raise HTTPException(400, "Upload a valid JPEG, PNG or WebP image.") from None
    except (Image.DecompressionBombError, Image.DecompressionBombWarning):
        raise HTTPException(413, "The image has too many pixels.") from None

    return model.predict(image, crop or None)


app.include_router(api)


if FRONTEND_DIST.is_dir():
    dist = FRONTEND_DIST.resolve()

    @app.get("/{path:path}", include_in_schema=False)
    def web_app(path: str):
        if path.startswith("api/"):
            raise HTTPException(404)
        target = (dist / path).resolve()
        if target.is_relative_to(dist) and target.is_file():
            return FileResponse(target)
        return FileResponse(dist / "index.html")
