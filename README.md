<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/banner-dark.svg">
  <img src="docs/banner-light.svg" alt="Plant Disease AI: web prototype for leaf-image diagnosis." width="100%">
</picture>

# Plant Disease Classification

Upload a photo of a leaf and get the likely disease, a confidence score and a heatmap of where the model looked. The project is also a study of **dataset bias**: how much of a plant disease model's accuracy comes from the leaf, and how much from the background.

**95.0% accuracy on lab photos, 52.1% on photos taken outdoors.** That gap is the subject of the research; see [Results](#results).

**Live demo:** <https://plant-disease-web-eight.vercel.app>

## Features

- Diagnosis across **14 crops and 26 diseases** (38 classes with the healthy ones)
- Answers **"not sure"** below a confidence threshold, and **"no leaf found"** for unrelated photos
- Heatmap showing which parts of the photo influenced the answer
- Symptoms and next steps for each disease
- Interface in English, Spanish, French and Hindi
- Small, fast API: inference runs on ONNX Runtime, without TensorFlow

## How it works

```mermaid
flowchart LR
    Photo["Leaf photo"] --> UI["React app"] --> API["FastAPI"]
    API --> Model["MobileNetV2 (ONNX)"]
    Model --> API --> UI
    Train["TensorFlow / Keras training"] -. exports .-> Model
```

## The research

This started as a team project on detecting plant diseases from leaf images with a CNN and MobileNet transfer learning in TensorFlow/Keras. The CNN overfitted, which we addressed with data cleaning and better labelling. A research paper was prepared and is not yet published.

### The problem

The PlantVillage images were photographed on plain backgrounds, and the background alone carries information about the class ([Noyan, 2022](https://arxiv.org/abs/2206.04374)). A model can score very well in the lab by learning that shortcut, then fail on photos from a real field.

### What this code does about it

| Risk | Measure |
| --- | --- |
| Photos of one leaf in both training and test data | Split by physical leaf; identical images are grouped too |
| Model learns the background | Leaves are cut out and pasted onto random backgrounds during training |
| Rare classes are neglected | Class-balanced sampling |
| Lab accuracy hides field failure | Tested on [PlantDoc](https://github.com/pratikkayal/PlantDoc-Dataset) photos taken outdoors |
| Overconfident answers | Confidence calibration and a "not sure" threshold, both fitted on validation data |
| Any photo gets a diagnosis | A separate "not a leaf" class |

### Experiments

| Model | Description |
| --- | --- |
| `cnn` | Small CNN trained from scratch |
| `baseline` | MobileNetV2 transfer learning on the original images |
| `debiased` | MobileNetV2 with background randomisation and balanced sampling |
| `field` | `debiased`, fine-tuned with PlantDoc training photos (used by the app) |

### Results

Test accuracy, from [`results/metrics.json`](results/metrics.json). The app shows the same figures on its Research page.

| Model | Lab photos (8,224) | New backgrounds (8,224) | Field photos (236) |
| --- | --- | --- | --- |
| `cnn` | 96.4% | 30.0% | 4.7% |
| `baseline` | 97.2% | 58.1% | 19.5% |
| `debiased` | 94.8% | 93.3% | 35.6% |
| `field` | 95.0% | 92.6% | **52.1%** |

![Test accuracy of the four models on lab photos, new backgrounds and field photos](results/model_comparison.png)

- **The dataset is biased.** A classifier that sees only 8 border pixels, and no leaf, is right 54.1% of the time. Always guessing the largest class gives 10.1%, and random guessing 2.6%. With the backgrounds swapped the same probe falls to 6.5%.
- **High lab accuracy can mislead.** The small CNN scores 96.4% in the lab and 4.7% in the field.
- **Background randomisation helps outdoors.** `baseline` and `debiased` never train on PlantDoc, so both can be compared on all 2,561 of its photos: 13.0% against 29.1%. It costs 2.4 points of lab accuracy.
- **A few field photos help more.** Fine-tuning on 1,962 PlantDoc photos raises field accuracy to 52.1% (95% confidence interval 45.8% to 58.5%).
- **"Not sure" removes some errors, not all.** The app gives a diagnosis for 48.3% of field photos and is right for 64.9% of those. The threshold was set for 75% on validation photos, so it did not carry over fully to the test set.

Two tests are easier than real use. The "new backgrounds" are unseen images, but leaves are pasted onto them the same way as in training, which favours the two models trained like that. The "not a leaf" examples (96.2% rejected) come from Imagenette, the same source as in training.

Per-class figures are in [`results/per_class_lab_test.csv`](results/per_class_lab_test.csv), with a [confusion matrix](results/confusion_matrix.png) and [training curves](results/training_curves.png). Most lab errors are between tomato diseases.

### Data

| | Images |
| --- | --- |
| PlantVillage, train / validation / test | 37,858 / 8,223 / 8,224 |
| PlantDoc, train / validation / test | 1,962 / 363 / 236 |

The 54,305 PlantVillage images form 21,323 leaf groups. Only 40,490 images come with a leaf ID; each of the others counts as its own leaf unless it is pixel-identical to another, so some leakage between splits cannot be ruled out for them.

## Run the app

You need Python 3.11 or newer and Node.js 22 or newer. The trained model is included in `models/`.

```bash
python -m venv .venv
source .venv/bin/activate            # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r backend/requirements.txt
uvicorn app.main:app --app-dir backend --port 8000
```

In a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open <http://localhost:5173>. The API documentation is at <http://localhost:8000/docs>.

### With Docker

One container serves both the API and the web app.

```bash
docker build -t leafcheck .
docker run -p 8000:8000 leafcheck
```

## Train the model

**Free GPU (recommended).** Create the upload bundle, then open [`ml/train_on_gpu.ipynb`](ml/train_on_gpu.ipynb) in Google Colab and follow its steps.

```bash
python ml/make_colab_bundle.py
```

**Your own machine.** This needs about 10 GB of free disk space and 16 GB of RAM. Without a GPU, expect many hours.

```bash
pip install -r ml/requirements.txt
python ml/run_all.py
```

The pipeline downloads the data, prepares it, trains the four models, evaluates them and exports `models/`. Run it again after an interruption and finished steps are skipped.

## API

| Method | Path | Purpose |
| --- | --- | --- |
| `POST` | `/api/predict` | Multipart `file` (JPEG, PNG or WebP) and optional `crop` |
| `GET` | `/api/model` | Model name, threshold and supported crops |
| `GET` | `/api/metrics` | Evaluation results |
| `GET` | `/api/health` | Is the model loaded? |

```bash
curl -F "file=@leaf.jpg" -F "crop=tomato" http://localhost:8000/api/predict
```

## Configuration

| Variable | Used by | Default |
| --- | --- | --- |
| `CORS_ORIGINS` | API | `http://localhost:5173,http://127.0.0.1:5173` |
| `MAX_UPLOAD_MB` | API | `10` |
| `MODEL_DIR` | API | `models/` |
| `METRICS_FILE` | API | `results/metrics.json` |
| `FRONTEND_DIST` | API | `frontend/dist` |
| `API_PROXY` | Development server | `http://localhost:8000` |
| `VITE_API_URL` | Web app build | same origin |

To host the web app and the API separately, set `VITE_API_URL` to the API's address when building the web app, and add the web app's address to `CORS_ORIGINS`.

## Deploy to Vercel

The live demo is one Vercel project: the web app is served as static files and the API runs as a Python function ([`api/index.py`](api/index.py), configured in [`vercel.json`](vercel.json)). From the repository root:

```bash
npx vercel login
npx vercel --prod
```

Keep the project's root directory set to the repository root.

## Development

```bash
pip install -r backend/requirements-dev.txt
ruff check . && ruff format --check .
cd backend && pytest
cd ../frontend && npm test && npm run build
```

```text
api/         entry point for Vercel
backend/     FastAPI service
frontend/    React web app (Vite)
ml/          data preparation, training, evaluation, export
models/      exported model
results/     metrics and figures
```

## Limitations

- A research prototype, not a diagnostic tool. Confirm results with a local agricultural expert.
- Only the listed crops are covered. A leaf from another plant may get a confident wrong answer.
- The disease advice and its translations have not been reviewed by agronomists or native speakers.

## Data and credits

- **PlantVillage**: Hughes and Salathé (2015), [dataset repository](https://github.com/spMohanty/PlantVillage-Dataset), CC BY-SA 3.0. The sample leaves in `frontend/public/samples` come from it.
- **PlantDoc**: Singh et al. (2020), [dataset repository](https://github.com/pratikkayal/PlantDoc-Dataset), CC BY 4.0.
- **Imagenette**: [fast.ai](https://github.com/fastai/imagenette), used for backgrounds and "not a leaf" examples.

## Author

**Meet Finava** · [Portfolio](https://meetfinava.vercel.app/en) · [LinkedIn](https://www.linkedin.com/in/meet-finava-732417272/) · [GitHub](https://github.com/MeetFinava)
