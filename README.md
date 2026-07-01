# 🎧 Spotify Popularity Prediction

A Machine Learning project that predicts the popularity category of a Spotify track based on its audio features using a complete Scikit-learn pipeline and a Streamlit web application.

The project demonstrates an end-to-end ML workflow—from data preprocessing and feature engineering to model training, evaluation, and deployment.

---

## 🚀 Features

- 🎵 Predicts song popularity from audio features
- 🧠 End-to-end Scikit-learn Pipeline
- 🏗️ Custom feature engineering using a custom transformer
- 🌲 Random Forest Classifier
- 🔍 Hyperparameter tuning with GridSearchCV
- 📊 Cross-validation for model stability
- 🎨 Interactive Streamlit web interface
- 💾 Serialized trained model using Joblib

---

## 🧩 Project Structure

```text
.
├── app.py                           # Streamlit web application
├── train_pipeline.py                # Model training pipeline
├── preprocessor.py                  # Custom preprocessing transformer
├── evaluation.py                    # Model evaluation
├── model.pkl                        # Trained model
├── requirements.txt
└── README.md
```

---

## 📊 Dataset

The project uses the Spotify Tracks dataset containing audio characteristics such as:

- Year
- Danceability
- Energy
- Acousticness
- Instrumentalness
- Loudness
- Liveness
- Speechiness
- Tempo
- Duration
- Key
- Mode
- Explicit

The original popularity score is converted into three classes:

| Popularity Score | Class  |
| ---------------- | ------ |
| 0 – 39           | Low    |
| 40 – 69          | Medium |
| 70 – 100         | High   |

---

## ⚙️ Machine Learning Pipeline

```
Raw Dataset
      │
      ▼
Feature Engineering
      │
      ▼
Custom Decade Transformer
      │
      ▼
ColumnTransformer
      │
      ├── One-Hot Encoding
      ├── Scaling
      └── Feature Selection
      │
      ▼
Random Forest Classifier
      │
      ▼
Prediction
```

---

## 🧠 Feature Engineering

A custom Scikit-learn transformer converts the release year into decades.

Example:

| Year | Decade |
| ---- | ------ |
| 1994 | 1990   |
| 2007 | 2000   |
| 2022 | 2020   |

This transformation is integrated directly into the training pipeline.

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib

---

## 📈 Model Evaluation

The project includes:

- Train/Test Split
- Classification Report
- Accuracy Score
- 5-Fold Cross Validation
- GridSearchCV Hyperparameter Tuning

---

## 🎯 Streamlit Application

The web application allows users to:

- Select audio features
- Configure track metadata
- Predict popularity instantly
- View prediction results interactively

---

## 💻 Installation

Clone the repository:

```bash
git clone https://github.com/sajouchi/Spotify_Song_Popularity_Prediction.git
```

Move into the project directory:

```bash
cd Spotify_Song_Popularity_Prediction
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
---

## 📌 Future Improvements

- Add feature importance visualization
- Compare multiple ML models
- Deploy online using Streamlit Community Cloud
- Improve UI/UX
- Add SHAP explainability
- Automatic retraining pipeline
- Docker support
- CI/CD with GitHub Actions

---

## 📷 Demo

<img width="900" alt="demo" src="snaps/demo1.png">
<img width="900" alt="demo" src="snaps/demo2.png">
<img width="900" alt="demo" src="snaps/demo3.png">

---

## 📚 What I Learned

Through this project I gained practical experience with:

- Building reusable ML pipelines
- Custom Scikit-learn transformers
- Feature engineering
- Hyperparameter tuning
- Cross-validation
- Model serialization with Joblib
- Streamlit deployment
- End-to-end machine learning workflow

---

## 👨‍💻 Author

**Gaurav Thapa**

B.Tech CSE (AI & ML)

Interested in Machine Learning, AI, Data Science, and Backend Development.

---

## ⭐ If you found this project interesting, consider giving it a star!
```
