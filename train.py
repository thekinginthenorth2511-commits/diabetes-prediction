from pathlib import Path
import json
import joblib
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score, roc_auc_score,
    classification_report, confusion_matrix
)
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "diabetes_prediction_dataset.csv"
MODEL_PATH = BASE_DIR / "diabetes_model.joblib"
METRICS_PATH = BASE_DIR / "model_comparison.csv"
METADATA_PATH = BASE_DIR / "model_metadata.json"

TARGET = "diabetes"
NUMERIC_FEATURES = [
    "age", "hypertension", "heart_disease", "bmi",
    "HbA1c_level", "blood_glucose_level"
]
CATEGORICAL_FEATURES = ["gender", "smoking_history"]
FEATURES = NUMERIC_FEATURES + CATEGORICAL_FEATURES


def main():
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}\n"
            "Place diabetes_prediction_dataset.csv in the same folder as train.py."
        )

    df = pd.read_csv(DATA_PATH)
    required = FEATURES + [TARGET]
    missing = [column for column in required if column not in df.columns]
    if missing:
        raise ValueError(f"Dataset is missing required columns: {missing}")

    df = df[required].copy()
    df = df.dropna(subset=[TARGET])
    X = df[FEATURES]
    y = pd.to_numeric(df[TARGET], errors="raise").astype(int)

    if set(y.unique()) != {0, 1}:
        raise ValueError("The diabetes target must contain both classes 0 and 1.")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    numeric_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])
    categorical_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore"))
    ])
    preprocessor = ColumnTransformer([
        ("numeric", numeric_pipeline, NUMERIC_FEATURES),
        ("categorical", categorical_pipeline, CATEGORICAL_FEATURES)
    ])

    candidates = {
        "Logistic Regression": LogisticRegression(
            max_iter=2000, class_weight="balanced", random_state=42
        ),
        "Decision Tree": DecisionTreeClassifier(
            class_weight="balanced", random_state=42
        ),
        "Random Forest": RandomForestClassifier(
            n_estimators=250, class_weight="balanced_subsample",
            random_state=42, n_jobs=-1
        ),
        "Gradient Boosting": GradientBoostingClassifier(random_state=42)
    }

    results = []
    trained = {}

    for name, estimator in candidates.items():
        pipeline = Pipeline([
            ("preprocessor", preprocessor),
            ("model", estimator)
        ])
        pipeline.fit(X_train, y_train)
        probabilities = pipeline.predict_proba(X_test)[:, 1]
        predictions = (probabilities >= 0.5).astype(int)

        auc = roc_auc_score(y_test, probabilities)
        row = {
            "model": name,
            "accuracy": accuracy_score(y_test, predictions),
            "precision": precision_score(y_test, predictions, zero_division=0),
            "recall": recall_score(y_test, predictions, zero_division=0),
            "f1_score": f1_score(y_test, predictions, zero_division=0),
            "roc_auc": auc
        }
        results.append(row)
        trained[name] = pipeline
        print(f"{name}: ROC-AUC={auc:.4f}, F1={row['f1_score']:.4f}")

    comparison = pd.DataFrame(results).sort_values("roc_auc", ascending=False)
    best_name = comparison.iloc[0]["model"]
    best_model = trained[best_name]
    best_probabilities = best_model.predict_proba(X_test)[:, 1]
    best_predictions = (best_probabilities >= 0.5).astype(int)

    comparison.to_csv(METRICS_PATH, index=False)
    joblib.dump(best_model, MODEL_PATH)

    metadata = {
        "target": TARGET,
        "best_model": best_name,
        "features": FEATURES,
        "numeric_features": NUMERIC_FEATURES,
        "categorical_features": CATEGORICAL_FEATURES,
        "threshold": 0.5,
        "test_rows": int(len(X_test)),
        "target_meaning": {"0": "No diabetes", "1": "Diabetes"}
    }
    METADATA_PATH.write_text(json.dumps(metadata, indent=4), encoding="utf-8")

    print("\nModel comparison:")
    print(comparison.to_string(index=False))
    print(f"\nSelected model: {best_name}")
    print("\nClassification report at threshold 0.5:")
    print(classification_report(y_test, best_predictions, zero_division=0))
    print("Confusion matrix:")
    print(confusion_matrix(y_test, best_predictions))
    print(f"\nSaved model: {MODEL_PATH}")
    print(f"Saved metrics: {METRICS_PATH}")


if __name__ == "__main__":
    main()
