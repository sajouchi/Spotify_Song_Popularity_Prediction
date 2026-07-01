import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from preprocessor import into_decade

pipeline = joblib.load(r"model.pkl")

data = pd.read_csv(r'train_data\train.csv')

def bin_popularity(score):
    if score < 40: return 0  
    if score < 70: return 1  
    return 2                 

data['popularity_class'] = data['popularity'].apply(bin_popularity)

X = data.drop(columns=['id', 'artists', 'name', 'popularity', 'release_date', 'popularity_class'], axis=1)
y = data['popularity_class'] 

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Running predictions on test set...")
y_pred = pipeline.predict(X_test)

acc = accuracy_score(y_test, y_pred)
print(f"\n--- Model Accuracy: {acc:.2f} ({acc*100:.1f}%) ---")

print("\n--- Detailed Classification Report ---")
print(classification_report(y_test, y_pred))