# 🦁 WildVision AI

WildVision AI is an AI-powered animal recognition system that identifies animals from images using a TensorFlow deep learning model and provides detailed information using the Wikipedia API.

## 🚀 Features

- 📷 Upload an image of an animal
- 🤖 AI-powered animal classification using TensorFlow/Keras
- 📊 Displays prediction confidence
- 🌍 Fetches animal information from Wikipedia
- ⚡ FastAPI backend for prediction API
- 🎨 Responsive frontend with modern UI
- ☁️ Deployed on Render (Backend) and Netlify (Frontend)

---

## 📸 Demo

### Frontend

https://heroic-pudding-4faa61.netlify.app/

### Backend API

https://wildvision-ai-4.onrender.com

API Documentation:

https://wildvision-ai-4.onrender.com/docs

---

## 🏗️ Project Architecture

```
                 User
                   │
                   ▼
          Upload Animal Image
                   │
                   ▼
         Frontend (HTML/CSS/JS)
                   │
                   ▼
         FastAPI Prediction API
                   │
        ┌──────────┴──────────┐
        ▼                     ▼
 TensorFlow Model      Wikipedia API
        │                     │
        └──────────┬──────────┘
                   ▼
          Prediction Result
                   │
                   ▼
       Animal Name + Confidence +
         Animal Information
```

---

## 🛠️ Tech Stack

### Frontend

- HTML5
- CSS3
- JavaScript

### Backend

- FastAPI
- TensorFlow / Keras
- NumPy
- Pillow
- Uvicorn

### APIs

- Wikipedia API

### Deployment

- Render (Backend)
- Netlify (Frontend)

---

## 📂 Project Structure

```
WildVision-AI/
│
├── api/
│   └── wikipedia_service.py
│
├── model/
│   ├── animal_classifier.keras
│   └── class_names.json
│
├── static/
│
├── templates/
│
├── main.py
├── requirements.txt
├── README.md
│
└── frontend/
    ├── index.html
    ├── style.css
    └── script.js
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/radadiyamukund007-cyber/WildVision-AI.git

cd WildVision-AI
```

### Create Virtual Environment

```bash
python -m venv animal-env
```

### Activate Environment

Windows

```bash
animal-env\Scripts\activate
```

Linux / Mac

```bash
source animal-env/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Backend

```bash
uvicorn main:app --reload
```

Server runs at

```
http://127.0.0.1:8000
```

API Docs

```
http://127.0.0.1:8000/docs
```

---

## 🌐 Run Frontend

Simply open

```
index.html
```

or run using VS Code Live Server.

---

## 📡 API Endpoint

### Predict Animal

**POST**

```
/predict
```

Input:

- Multipart Form Data
- Image File

Example Response

```json
{
  "animal": "Lion",
  "confidence": 96.42,
  "information": {
    "title": "Lion",
    "summary": "The lion is a large cat of the genus Panthera..."
  }
}
```

---

## 🧠 Model

- TensorFlow/Keras CNN
- Multi-class Animal Classification
- Image Size: 224×224
- Softmax Output Layer

---

## 📊 Dataset

Animal Image Dataset

- 90 Animal Classes
- Thousands of Images
- Kaggle Dataset

Dataset Source

https://www.kaggle.com/datasets/iamsouravbanerjee/animal-image-dataset-90-different-animals

---

## 📈 Future Improvements

- 🔍 Support 1000+ animal species
- 📍 Animal habitat maps
- 🎙️ Voice-based animal search
- 📱 Mobile application
- 🌐 Multilingual support
- 🦜 Endangered species information
- 📸 Real-time camera detection

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository

2. Create a feature branch

```bash
git checkout -b feature-name
```

3. Commit changes

```bash
git commit -m "Added new feature"
```

4. Push

```bash
git push origin feature-name
```

5. Open a Pull Request

---

## 👨‍💻 Author

**Mukund Radadiya**

B.Tech Artificial Intelligence & Machine Learning

GitHub:
https://github.com/radadiyamukund007-cyber

LinkedIn:
linkedin.com/in/radadiya-mukund-7a9a0640b

---

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub.
