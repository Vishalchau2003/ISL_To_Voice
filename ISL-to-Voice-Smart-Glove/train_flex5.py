import pandas as pd
import numpy as np
import joblib
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.pipeline import make_pipeline
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

GESTURES = ["straight", "slight", "half", "full", "tap"]
WINDOW_SIZE = 15
DATA_DIR = Path("dataset")
MODEL_PATH = "flex5_model.pkl"


def extract_features(values):
    return [
        np.mean(values),
        np.std(values),
        np.min(values),
        np.max(values)
    ]


def main():
    X = []
    y = []

    for gesture in GESTURES:
        csv_path = DATA_DIR / f"{gesture}.csv"
        if not csv_path.exists():
            raise FileNotFoundError(f"Missing dataset file: {csv_path}")

        df = pd.read_csv(csv_path)
        values = df["flex"].values

        for i in range(0, len(values) - WINDOW_SIZE + 1, WINDOW_SIZE):
            window = values[i:i + WINDOW_SIZE]
            X.append(extract_features(window))
            y.append(gesture)

    X = np.array(X)
    y = np.array(y)

    print(f"Total windows extracted: {len(X)}")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = make_pipeline(
        StandardScaler(),
        SVC(kernel="rbf", C=1.0, gamma="scale", probability=True)
    )

    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    print(f"\nTest Accuracy: {accuracy_score(y_test, y_pred):.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred, labels=GESTURES))

    joblib.dump(model, MODEL_PATH)
    print(f"\nModel saved to {MODEL_PATH}")


if __name__ == "__main__":
    main()
