# src/model.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

def temporal_split(X: pd.DataFrame, y: pd.Series, test_size: float = 0.25):
    return train_test_split(X, y, test_size=test_size, shuffle=False)

def logistic_baseline():
    return Pipeline([
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(max_iter=1000))
    ])

def random_forest_model():
    return RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        class_weight="balanced"
    )

def evaluate(y_true, y_pred):
    return {
        "accuracy": accuracy_score(y_true, y_pred),
        "report": classification_report(y_true, y_pred)
    }