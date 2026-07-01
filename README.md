# 🎧 Spotify Popularity Prediction

An end-to-end Machine Learning project that predicts a Spotify track's popularity category from its audio features using a Scikit-learn Pipeline and an interactive Streamlit web application.

The project demonstrates the complete ML workflow—from preprocessing and feature engineering to model training, evaluation, and deployment.

---

## 🚀 Features

- 🎵 Predict song popularity from Spotify audio features
- 🧠 End-to-end Scikit-learn Pipeline
- 🏗️ Custom feature engineering with a custom transformer
- 🌲 Random Forest Classifier
- 🔍 Hyperparameter tuning using GridSearchCV
- 📊 5-Fold Cross Validation
- 🎨 Interactive Streamlit interface
- 💾 Model serialization with Joblib

---

## 🧩 Project Structure

```text
.
├── app.py                     # Streamlit application
├── train_pipeline.py          # Train and save the ML model
├── evaluation.py              # Model evaluation
├── preprocessor.py            # Custom transformer
├── requirements.txt
├── train_data/
│   └── train.csv
├── snaps/
│   ├── demo1.png
│   ├── demo2.png
│   └── demo3.png
└── README.md
```

---

## 📊 Dataset

The model uses Spotify audio features such as:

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

The original popularity score is converted into three categories:

| Popularity Score | Class  |
| ---------------- | ------ |
| 0–39             | Low    |
| 40–69            | Medium |
| 70–100           | High   |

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
- Accuracy Score
- Classification Report
- 5-Fold Cross Validation
- GridSearchCV Hyperparameter Tuning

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

Install the required packages:

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

### Step 1 — Train the model

Run the training pipeline to generate the trained model.

```bash
python train_pipeline.py
```

This will create:

```text
model.pkl
```

in the project directory.

> **Note:** The Streamlit application requires `model.pkl`. If it doesn't exist, the application will not start.

---

### Step 2 — Launch the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal (usually `http://localhost:8501`).

---

## 📷 Demo

### Home Screen

<img src="snaps/demo1.png" width="900">

### Enter Song Features

<img src="snaps/demo2.png" width="900">

### Prediction Result

<img src="snaps/demo3.png" width="900">

---

## 📌 Future Improvements

- Compare multiple ML algorithms
- Feature importance visualization
- SHAP explainability
- Model versioning
- Docker support
- GitHub Actions for CI/CD
- Online deployment

---

## 📚 What I Learned

This project helped me gain practical experience with:

- Machine Learning Pipelines
- Custom Scikit-learn Transformers
- Feature Engineering
- Hyperparameter Tuning
- Cross Validation
- Model Serialization
- Streamlit Deployment
- End-to-End ML Development

---

## 👨‍💻 Author

**Gaurav Thapa**

B.Tech CSE (AI & ML)

Interested in Machine Learning, AI, Data Science, and Backend Development.

---

## ⭐ If you found this project useful, consider giving it a star!
