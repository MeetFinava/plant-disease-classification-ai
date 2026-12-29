<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/banner-dark.svg">
  <img src="docs/banner-light.svg" alt="Plant Disease AI: web prototype for leaf-image diagnosis." width="100%">
</picture>

<p align="center">
![React 18](https://img.shields.io/badge/React_18-1a1a1a?style=flat-square&logo=react&logoColor=white)
![Material UI](https://img.shields.io/badge/Material_UI-1a1a1a?style=flat-square&logo=mui&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-1a1a1a?style=flat-square&logo=fastapi&logoColor=white)
![Python](https://img.shields.io/badge/Python-1a1a1a?style=flat-square&logo=python&logoColor=white)
</p>

# Plant Disease Classification

A web app where you upload a photo of a leaf and see a diagnosis: plant, disease and confidence. It is the web side of a team project on detecting plant diseases from leaf images.

> [!IMPORTANT]
> **The predictions in this repository are simulated.** The API looks at the colours in the photo and uses random numbers to pick a result. The trained model and its training code are not included. Do not use the results for real plant care.

## 🔬 The research behind it

In the team project we identified plant diseases from leaf images with a **CNN** and **MobileNet transfer learning** in TensorFlow/Keras. The CNN was overfitting, which we solved through data cleaning and better labelling. We prepared a research paper, which is not published yet.

## ✨ What is in this repository

- 📷 Drag-and-drop photo upload with a plant selector
- 📊 Result view with the top three predictions and confidence scores
- 🌿 Plant information and contact pages
- 🌍 Interface in English, Spanish, French and Hindi
- ⚡ FastAPI service with `/predict`, `/classes` and `/health`, covering 22 classes across apple, tomato, potato, corn, grape and pepper

## 🧭 How it fits together

```mermaid
flowchart LR
    Photo["Leaf photo"] --> UI["React app"] --> API["FastAPI /predict"]
    API --> Sim["Simulated prediction<br/>(a trained model belongs here)"]
    Sim --> UI
```

## 🚀 Run it on your computer

**You need:** Python 3.9 or newer and Node.js.

### Backend

```bash
git clone https://github.com/MeetFinava/plant-disease-classification-ai.git
cd plant-disease-classification-ai/plant-disease-app-backend
python -m venv venv
source venv/bin/activate        # Windows PowerShell: .\venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

API documentation: <http://localhost:8000/docs>

### Frontend

In a second terminal:

```bash
cd plant-disease-classification-ai/plant-disease-app-frontend
npm install
npm start
```

Open <http://localhost:3000>. The app calls `http://localhost:8000`; set `REACT_APP_API_URL` to use another address.

## 📂 Folders

```text
plant-disease-app-backend/    FastAPI service (main.py)
plant-disease-app-frontend/   React app (src/pages, src/components)
```

## 🔮 To make it a real classifier

- Add the trained model and the training code
- Report accuracy, precision, recall and a confusion matrix on a separate test set
- Match the plant list in the interface with what the model supports (cherry and strawberry are shown but not yet covered)

## 👤 Author

**Meet Finava** · [Portfolio](https://meetfinava.vercel.app/en) · [LinkedIn](https://www.linkedin.com/in/meet-finava-732417272/) · [GitHub](https://github.com/MeetFinava)
