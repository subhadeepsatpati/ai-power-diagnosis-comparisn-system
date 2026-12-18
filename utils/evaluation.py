import os
import joblib
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    ConfusionMatrixDisplay
)

# ============================================
# Project Paths
# ============================================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATASET_PATH = os.path.join(BASE_DIR, "dataset", "Training.csv")
MODELS_PATH = os.path.join(BASE_DIR, "models")

# ============================================
# Load Dataset
# ============================================
df = pd.read_csv(DATASET_PATH)

df = df.loc[:, ~df.columns.str.contains("^Unnamed")]
df = df.drop_duplicates()

X = df.drop("prognosis", axis=1)
y = df["prognosis"]

encoder = LabelEncoder()
y = encoder.fit_transform(y)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# ============================================
# Load Models
# ============================================
rf = joblib.load(os.path.join(MODELS_PATH, "random_forest.pkl"))
svm = joblib.load(os.path.join(MODELS_PATH, "svm.pkl"))
xgb = joblib.load(os.path.join(MODELS_PATH, "xgboost.pkl"))

models = {
    "Random Forest": rf,
    "SVM": svm,
    "XGBoost": xgb
}

results = []

# ============================================
# Evaluate Models
# ============================================
for name, model in models.items():

    print("\n" + "=" * 60)
    print(name)
    print("=" * 60)

    y_pred = model.predict(X_test)

    acc = accuracy_score(y_test, y_pred)
    pre = precision_score(y_test, y_pred, average="weighted", zero_division=0)
    rec = recall_score(y_test, y_pred, average="weighted", zero_division=0)
    f1 = f1_score(y_test, y_pred, average="weighted", zero_division=0)

    print(f"Accuracy : {acc:.4f}")
    print(f"Precision: {pre:.4f}")
    print(f"Recall   : {rec:.4f}")
    print(f"F1 Score : {f1:.4f}")

    print("\nClassification Report\n")
    print(classification_report(
        y_test,
        y_pred,
        zero_division=0
    ))

    results.append([name, acc, pre, rec, f1])

    # Confusion Matrix
    disp = ConfusionMatrixDisplay.from_predictions(
        y_test,
        y_pred,
        xticks_rotation=90
    )

    plt.title(f"{name} Confusion Matrix")
    plt.show()

# ============================================
# Comparison Table
# ============================================
results_df = pd.DataFrame(
    results,
    columns=[
        "Model",
        "Accuracy",
        "Precision",
        "Recall",
        "F1 Score"
    ]
)

print("\n")
print("=" * 60)
print("Model Comparison")
print("=" * 60)

print(results_df)

# ============================================
# Accuracy Bar Chart
# ============================================
plt.figure(figsize=(8,5))

plt.bar(
    results_df["Model"],
    results_df["Accuracy"]
)

plt.title("Model Accuracy Comparison")
plt.xlabel("Models")
plt.ylabel("Accuracy")

plt.ylim(0, 1.05)

plt.show()