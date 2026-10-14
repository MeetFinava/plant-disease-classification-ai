# 🌿 Plant Disease Classification

**An AI-powered plant disease detection system that helps identify plant diseases from leaf images and provides useful treatment recommendations.**

## 📌 About the Project

Plant Disease Classification is an AI/ML-based application designed to detect plant diseases using images of plant leaves. The system analyzes an uploaded image using a deep learning model and predicts the corresponding disease class.

The goal of this project is to help farmers, gardeners, and agricultural enthusiasts identify potential plant diseases at an early stage and access relevant information about possible treatments.

The application combines a deep learning model with a FastAPI backend and a React frontend to provide an interactive and user-friendly experience.

## ✨ Features

- 🌱 **AI-Powered Disease Detection:** Classifies plant diseases from leaf images using a trained deep learning model.
- 🖼️ **Image Upload:** Upload a plant leaf image for disease prediction.
- 🔍 **Disease Classification:** Identifies the predicted disease class based on the input image.
- 💊 **Treatment Recommendations:** Provides relevant treatment suggestions based on the predicted disease.
- 🌐 **Interactive Web Interface:** React-based frontend for a smooth user experience.
- ⚡ **Fast API Backend:** FastAPI handles image processing and model inference.
- 🧠 **Deep Learning Integration:** Uses a trained model saved as `plant_disease_model.h5`.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| TensorFlow / Keras | Deep learning model and inference |
| FastAPI | Backend API development |
| React | Frontend development |
| NumPy | Numerical operations |
| Pillow / OpenCV | Image processing, if used in the implementation |
| Uvicorn | Running the FastAPI server |

## 🏗️ System Architecture

```text
             User
               |
               v
       React Frontend
               |
        Upload Leaf Image
               |
               v
       FastAPI Backend
               |
               v
      Image Preprocessing
               |
               v
   Trained Deep Learning Model
    plant_disease_model.h5
               |
               v
       Disease Prediction
               |
               v
   Treatment Recommendation
               |
               v
      Result on React UI
```

## 📂 Project Structure

```text
Plant-Disease-Classification/
│
├── backend/
│   ├── main.py
│   ├── plant_disease_model.h5
│   ├── requirements.txt
│   └── ...
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── ...
│
├── README.md
└── .gitignore
```

*Note: Update the folder names and file paths to match your actual repository structure.*

## ⚙️ Installation and Setup

### Prerequisites

Make sure you have installed:

- Python 3.10 or another version supported by your dependencies
- Node.js and npm
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Plant-Disease-Classification.git
cd Plant-Disease-Classification
```

### 2. Set Up the Backend

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

The backend should now be available at:

- API: `http://127.0.0.1:8000`
- Interactive API documentation: `http://127.0.0.1:8000/docs`

### 3. Set Up the Frontend

Open a new terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install the dependencies:

```bash
npm install
```

Start the React development server:

```bash
npm run dev
```

If your project uses Create React App instead of Vite, use the appropriate start command configured in `package.json`.

Open the local URL displayed in your terminal to access the application.

## 🚀 How to Use

1. Start the FastAPI backend and React frontend.
2. Open the application in your browser.
3. Upload an image of a plant leaf.
4. Submit the image for analysis.
5. The trained model processes the image and predicts the disease class.
6. View the prediction and the associated treatment recommendations.

## 🧠 Machine Learning Workflow

The disease classification pipeline follows these general steps:

1. **Image Input:** Receive a plant leaf image from the user.
2. **Preprocessing:** Resize and normalize the image according to the model's input requirements.
3. **Model Inference:** Pass the processed image to the trained deep learning model.
4. **Classification:** Determine the predicted class from the model's output.
5. **Result Generation:** Return the prediction to the frontend.
6. **Treatment Guidance:** Display the associated treatment information when available.

The trained model is stored in the `plant_disease_model.h5` file.

## 🔮 Future Improvements

- 📱 Develop a mobile application using React Native.
- 🌍 Add multilingual support for regional languages.
- 📊 Display prediction confidence scores.
- 📚 Expand the dataset to cover additional crops and diseases.
- ☁️ Deploy the application to a cloud platform.
- 🐳 Containerize the application using Docker.
- 🌾 Add more detailed disease information and treatment guidance.
- 📈 Evaluate model performance using precision, recall, F1-score, and a confusion matrix.

## ⚠️ Disclaimer

This application provides AI-generated disease predictions and general treatment guidance for educational and informational purposes. Predictions may be inaccurate, and treatment recommendations should be verified with a qualified agricultural expert before practical use.

## 👨‍💻 Author

**Meet Finava**

Computer Science Engineer | AI/ML Developer

- GitHub: [@MeetFinava](https://github.com/MeetFinava)
- LinkedIn: [Add your LinkedIn profile](https://www.linkedin.com/)

## ⭐ Support

If you find this project useful, consider giving the repository a star ⭐ on GitHub.

---

*Built with Python, deep learning, FastAPI, and React to explore AI-powered solutions for smarter agriculture.*
