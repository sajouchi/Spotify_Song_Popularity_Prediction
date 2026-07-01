import pandas as pd
import numpy as np
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from preprocessor import into_decade  

print("Loading data...")
data = pd.read_csv(r'train_data\train.csv')

def bin_popularity(score):
    if score < 40: return 0 
    if score < 70: return 1  
    return 2                 

data['popularity_class'] = data['popularity'].apply(bin_popularity)

X = data.drop(columns=['id', 'artists', 'name', 'popularity', 'release_date', 'popularity_class'])
y = data['popularity_class'] 

decade_pipe = Pipeline(steps=[
    ('decade_encode', into_decade()),
    ('encode_decode', OneHotEncoder(sparse_output=False, handle_unknown='ignore'))
])

scaling_col = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='mean')),
    ('scaler', MinMaxScaler())
])

preprocess = ColumnTransformer(
    transformers=[
        ('add_decades', decade_pipe, ['year']),
        ('keep_year', 'passthrough', ['year']),  # Keeping year
        ('scalling', scaling_col, ['duration_ms', 'loudness', 'tempo', 'key'])
    ],
    remainder='passthrough',
    verbose=False
)

model_pipeline = Pipeline(steps=[
    ('preprocessor', preprocess),
    ('model', RandomForestClassifier(n_estimators=150, max_depth=20, random_state=42))
])

print("Training model (this may take a minute)...")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model_pipeline.fit(X_train, y_train)


print("\nValidating on Test Set...")
preds = model_pipeline.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, preds):.2f}")
print("\nClassification Report:")
print(classification_report(y_test, preds))

joblib.dump(model_pipeline, 'model_with_pipeline.pkl')
print("\nSuccess! Saved 'model_with_pipeline.pkl'. Use this in your app.")