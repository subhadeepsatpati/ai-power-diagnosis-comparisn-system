import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.pipeline import Pipeline

from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from xgboost import XGBClassifier

from sklearn.metrics import accuracy_score

# ============================================
# Get Project Root Folder
# ============================================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATASET_PATH = os.path.join(BASE_DIR, "dataset", "Training.csv")
MODELS_PATH = os.path.join(BASE_DIR, "models")

# ============================================
# Load Dataset
# ============================================
df = pd.read_csv(DATASET_PATH)

# Remove unwanted column if present
df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

# Remove duplicate rows
df = df.drop_duplicates()

print("=" * 50)
print("Dataset Loaded Successfully")
print("=" * 50)

print("Dataset Shape :", df.shape)

# ============================================
# Features & Target
# ============================================
X = df.drop("prognosis", axis=1)
y = df["prognosis"]

# ============================================
# Encode Labels
# ============================================
encoder = LabelEncoder()
y = encoder.fit_transform(y)

# ============================================
# Create Models Folder
# ============================================
os.makedirs(MODELS_PATH, exist_ok=True)

# Save Label Encoder
joblib.dump(
    encoder,
    os.path.join(MODELS_PATH, "label_encoder.pkl")
)

# ============================================
# Train-Test Split
# ============================================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("Training Shape :", X_train.shape)
print("Testing Shape  :", X_test.shape)

# ============================================
# Random Forest
# ============================================
print("\nTraining Random Forest...")

rf = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

rf.fit(X_train, y_train)

rf_pred = rf.predict(X_test)

rf_acc = accuracy_score(y_test, rf_pred)

print("Random Forest Accuracy :", rf_acc)

joblib.dump(
    rf,
    os.path.join(MODELS_PATH, "random_forest.pkl")
)

# ============================================
# SVM
# ============================================
print("\nTraining SVM...")

svm = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", SVC(
        kernel="rbf",
        probability=True,
        random_state=42
    ))
])

svm.fit(X_train, y_train)

svm_pred = svm.predict(X_test)

svm_acc = accuracy_score(y_test, svm_pred)

print("SVM Accuracy :", svm_acc)

joblib.dump(
    svm,
    os.path.join(MODELS_PATH, "svm.pkl")
)

# ============================================
# XGBoost
# ============================================
print("\nTraining XGBoost...")

xgb = XGBClassifier(
    objective="multi:softprob",
    eval_metric="mlogloss",
    num_class=len(encoder.classes_),
    n_estimators=200,
    random_state=42
)

xgb.fit(X_train, y_train)

xgb_pred = xgb.predict(X_test)

xgb_acc = accuracy_score(y_test, xgb_pred)

print("XGBoost Accuracy :", xgb_acc)

joblib.dump(
    xgb,
    os.path.join(MODELS_PATH, "xgboost.pkl")
)

# ============================================
# Final Output
# ============================================
print("\n" + "=" * 50)
print("All Models Trained Successfully")
print("=" * 50)

print("Random Forest :", rf_acc)
print("SVM           :", svm_acc)
print("XGBoost       :", xgb_acc)

print("\nModels are saved in:")
print(MODELS_PATH)